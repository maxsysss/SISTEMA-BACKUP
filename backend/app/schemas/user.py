from pydantic import BaseModel
from datetime import datetime

class UserResponse(BaseModel):
    id_usuario: int
    nome: str
    email: str
    perfil: str
    status: str
    data_criacao: datetime | None

    class Config:
        from_attributes = True
        
class UserUpdate(BaseModel):
    nome: str | None = None
    email: str | None = None