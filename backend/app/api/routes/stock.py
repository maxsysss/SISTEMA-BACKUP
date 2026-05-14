from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session
from typing import Optional
from decimal import Decimal

from app.db.database import get_db
from app.models.products import Produto
from app.models.stock_movement import StockMovement

router = APIRouter(prefix="/stock", tags=["stock"])


class StockInRequest(BaseModel):
    product_id: int
    quantity: int = Field(..., gt=0, description="Quantity must be greater than zero")
    unit_price: Optional[Decimal] = Field(None, ge=0)
    notes: Optional[str] = None


@router.post("/in", status_code=status.HTTP_201_CREATED)
def register_stock_in(
    payload: StockInRequest,
    db: Session = Depends(get_db)
):
    # Find the product
    product = db.query(Produto).filter(Produto.id == payload.product_id).first()
    
    if not product:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product not found"
        )
    
    # Create the movement
    movement = StockMovement(
        product_id=payload.product_id,
        type="in",
        quantity=payload.quantity,
        unit_price=payload.unit_price,
        notes=payload.notes
    )
    db.add(movement)
    
    # Update the product stock
    product.estoque_atual += payload.quantity
    
    db.commit()
    db.refresh(movement)
    db.refresh(product)
    
    return {
        "message": "Stock entry registered successfully",
        "movement_id": movement.id,
        "product_id": product.id,
        "product_name": product.nome,
        "quantity_added": payload.quantity,
        "current_stock": product.estoque_atual
    }