from pydantic import BaseModel, Field
from typing import Optional

#melhorias importantes (limita mínimo e máximo)
class ClienteCreate(BaseModel):
    nome: str = Field(..., min_length=3, max_length=150)
    telefone_whatsapp: str = Field(..., min_length=8, max_length=20)
    cpf_cnpj: Optional[str] = Field(None, min_length=11, max_length=20)
    endereco: Optional[str] = Field(None, max_length=255)


class ClienteResponse(BaseModel):
    id_cliente: int
    nome: str
    telefone_whatsapp: str
    cpf_cnpj: Optional[str]
    endereco: Optional[str]

    class Config:
        from_attributes = True