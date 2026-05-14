from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError
from typing import List
from datetime import datetime
from decimal import Decimal

from app.db.database import get_db
from app.models.products import Produto
from app.models.service_order import ServiceOrder
from app.models.service_order_item import ServiceOrderItem
from app.models.stock_movement import StockMovement

router = APIRouter(prefix="/service-orders", tags=["service-orders"])


class ServiceOrderItemCreate(BaseModel):
    product_id: int
    quantity: int = Field(..., gt=0)
    unit_price: Decimal = Field(..., ge=0)


class ServiceOrderCreate(BaseModel):
    customer_name: str
    equipment: str
    description: str | None = None
    items: List[ServiceOrderItemCreate]


@router.post("", status_code=status.HTTP_201_CREATED)
def create_service_order(
    payload: ServiceOrderCreate,
    db: Session = Depends(get_db)
):
    """Cria uma Ordem de Serviço com status 'open' (sem baixar estoque ainda)"""
    total = sum(item.quantity * item.unit_price for item in payload.items)
    
    order = ServiceOrder(
        customer_name=payload.customer_name,
        equipment=payload.equipment,
        description=payload.description,
        status="open",
        total_value=total
    )
    db.add(order)
    db.flush()  # gera o ID antes do commit
    
    for item_data in payload.items:
        item = ServiceOrderItem(
            service_order_id=order.id,
            product_id=item_data.product_id,
            quantity=item_data.quantity,
            unit_price=item_data.unit_price
        )
        db.add(item)
    
    db.commit()
    db.refresh(order)
    
    return {
        "id": order.id,
        "status": order.status,
        "total_value": float(order.total_value),
        "message": "Service order created successfully"
    }


@router.post("/{order_id}/confirm", status_code=status.HTTP_200_OK)
def confirm_service_order(
    order_id: int,
    db: Session = Depends(get_db)
):
    """
    Confirma a OS e faz a BAIXA AUTOMÁTICA do estoque.
    Operação ATÔMICA: se qualquer produto não tiver estoque, NADA é alterado.
    """
    try:
        # Busca a OS com seus itens
        order = db.query(ServiceOrder).filter(ServiceOrder.id == order_id).first()
        
        if not order:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Service order not found"
            )
        
        if order.status == "confirmed":
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Service order is already confirmed"
            )
        
        if order.status == "cancelled":
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Cannot confirm a cancelled service order"
            )
        
        if not order.items:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Service order has no items"
            )
        
        # ===== VALIDAÇÃO PRÉVIA (antes de alterar qualquer coisa) =====
        # Verifica se TODOS os produtos têm estoque suficiente
        produtos_validados = []
        for item in order.items:
            produto = db.query(Produto).filter(Produto.id == item.product_id).with_for_update().first()
            
            if not produto:
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail=f"Product ID {item.product_id} not found"
                )
            
            if produto.estoque_atual < item.quantity:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail=f"Insufficient stock for product '{produto.nome}'. "
                           f"Available: {produto.estoque_atual}, Required: {item.quantity}"
                )
            
            produtos_validados.append((produto, item))
        
        # ===== EXECUÇÃO ATÔMICA =====
        # Só chega aqui se TODOS os produtos têm estoque
        for produto, item in produtos_validados:
            # Baixa do estoque
            produto.estoque_atual -= item.quantity
            
            # Registra movimentação de saída
            movement = StockMovement(
                product_id=produto.id,
                type="out",
                quantity=item.quantity,
                unit_price=item.unit_price,
                notes=f"Service Order #{order.id} - {order.customer_name}"
            )
            db.add(movement)
        
        # Confirma a OS
        order.status = "confirmed"
        order.confirmed_at = datetime.utcnow()
        
        db.commit()
        db.refresh(order)
        
        return {
            "id": order.id,
            "status": order.status,
            "confirmed_at": order.confirmed_at,
            "items_processed": len(order.items),
            "message": "Service order confirmed and stock updated successfully"
        }
    
    except HTTPException:
        db.rollback()
        raise
    except SQLAlchemyError as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Database error: {str(e)}"
        )