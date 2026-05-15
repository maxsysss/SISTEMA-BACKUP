from sqlalchemy.orm import Session
from fastapi import HTTPException
from app.models.client import Client
from app.schemas.client import ClientCreate

def create_client(db: Session, client: ClientCreate) -> Client:
    if client.cpf_cnpj:
        existing = db.query(Client).filter(
            Client.cpf_cnpj == client.cpf_cnpj
        ).first()

        if existing:
            raise HTTPException(
                status_code=400,
                detail="CPF/CNPJ already registered"
            )

    new_client = Client(**client.dict())

    db.add(new_client)
    db.commit()
    db.refresh(new_client)

    return new_client