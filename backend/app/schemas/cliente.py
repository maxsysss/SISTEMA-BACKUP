from pydantic import BaseModel, Field
from typing import Optional


class ClienteCreate(BaseModel):
    nome: str = Field(..., max_length=150)
    telefone_whatsapp: str = Field(..., max_length=20)
    cpf_cnpj: Optional[str] = Field(None, max_length=20)
    endereco: Optional[str]


class ClienteResponse(BaseModel):
    id_cliente: int
    nome: str
    telefone_whatsapp: str
    cpf_cnpj: Optional[str]
    endereco: Optional[str]

    class Config:
        from_attributes = True