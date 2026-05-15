from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.schemas.client import ClientCreate, ClientResponse
from app.services.client_service import create_client

router = APIRouter(prefix="/clients", tags=["Clients"])

@router.post("/", response_model=ClientResponse)
def create(client: ClientCreate, db: Session = Depends(get_db)):
    return create_client(db, client)