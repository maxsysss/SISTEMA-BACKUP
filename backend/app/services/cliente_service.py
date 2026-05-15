from sqlalchemy.orm import Session
from fastapi import HTTPException

from app.models.cliente import Cliente
from app.schemas.cliente import ClienteCreate


def criar_cliente(db: Session, cliente: ClienteCreate) -> Cliente:
    # 🔍 Validação de CPF/CNPJ único
    if cliente.cpf_cnpj:
        existente = db.query(Cliente).filter(
            Cliente.cpf_cnpj == cliente.cpf_cnpj
        ).first()

        if existente:
            raise HTTPException(
                status_code=400,
                detail="CPF/CNPJ já cadastrado"
            )

    # 🧱 Criação
    novo_cliente = Cliente(**cliente.dict())

    db.add(novo_cliente)
    db.commit()
    db.refresh(novo_cliente)

    return novo_cliente