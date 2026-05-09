from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.schemas.cliente import ClienteCreate, ClienteResponse
from app.services.cliente_service import criar_cliente

router = APIRouter(prefix="/clientes", tags=["Clientes"])


@router.post("/", response_model=ClienteResponse)
def criar(cliente: ClienteCreate, db: Session = Depends(get_db)):
    return criar_cliente(db, cliente)