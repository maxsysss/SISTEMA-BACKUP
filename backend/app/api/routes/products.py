from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session
from typing import Optional, List
from decimal import Decimal

from app.db.database import get_db
from app.models.products import Produto

router = APIRouter(prefix="/products", tags=["products"])


# SCHEMAS 

class ProductCreate(BaseModel):
    nome: str = Field(..., min_length=1, max_length=255)
    descricao: Optional[str] = None
    categoria: str = Field(..., min_length=1, max_length=100)
    preco_custo: Decimal = Field(..., ge=0)
    preco_venda: Decimal = Field(..., ge=0)
    estoque_atual: int = Field(default=0, ge=0)


class ProductUpdate(BaseModel):
    nome: Optional[str] = Field(None, min_length=1, max_length=255)
    descricao: Optional[str] = None
    categoria: Optional[str] = Field(None, min_length=1, max_length=100)
    preco_custo: Optional[Decimal] = Field(None, ge=0)
    preco_venda: Optional[Decimal] = Field(None, ge=0)
    estoque_atual: Optional[int] = Field(None, ge=0)


class ProductResponse(BaseModel):
    id: int
    nome: str
    descricao: Optional[str]
    categoria: str
    preco_custo: Decimal
    preco_venda: Decimal
    estoque_atual: int

    class Config:
        from_attributes = True


# ENDPOINTS 

@router.get("", response_model=List[ProductResponse])
def list_products(
    skip: int = 0,
    limit: int = 100,
    categoria: Optional[str] = None,
    db: Session = Depends(get_db)
):
    """Lista todos os produtos com paginação e filtro opcional por categoria"""
    query = db.query(Produto)
    
    if categoria:
        query = query.filter(Produto.categoria == categoria)
    
    return query.offset(skip).limit(limit).all()


@router.get("/{product_id}", response_model=ProductResponse)
def get_product(product_id: int, db: Session = Depends(get_db)):
    """Busca um produto específico pelo ID"""
    product = db.query(Produto).filter(Produto.id == product_id).first()
    
    if not product:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product not found"
        )
    
    return product


@router.post("", response_model=ProductResponse, status_code=status.HTTP_201_CREATED)
def create_product(payload: ProductCreate, db: Session = Depends(get_db)):
    """Cria um novo produto"""
    product = Produto(**payload.model_dump())
    
    db.add(product)
    db.commit()
    db.refresh(product)
    
    return product


@router.put("/{product_id}", response_model=ProductResponse)
def update_product(
    product_id: int,
    payload: ProductUpdate,
    db: Session = Depends(get_db)
):
    """Atualiza dados de um produto existente"""
    product = db.query(Produto).filter(Produto.id == product_id).first()
    
    if not product:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product not found"
        )
    
    # atualiza os campos que foram enviado (exclude_unset=True)
    update_data = payload.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(product, field, value)
    
    db.commit()
    db.refresh(product)
    
    return product


@router.delete("/{product_id}", status_code=status.HTTP_200_OK)
def delete_product(product_id: int, db: Session = Depends(get_db)):
    """Remove um produto"""
    product = db.query(Produto).filter(Produto.id == product_id).first()
    
    if not product:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product not found"
        )
    
    db.delete(product)
    db.commit()
    
    return {"message": "Product deleted successfully", "id": product_id}