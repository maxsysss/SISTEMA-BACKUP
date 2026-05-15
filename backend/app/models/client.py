from sqlalchemy import Column, Integer, String, Text, Date
from datetime import date
from app.db.database import base

class Client(base):
    __tablename__ = "clientes"

    id_cliente = Column(Integer, primary_key=True, index=True)
    nome = Column(String(150), nullable=False)
    telefone_whatsapp = Column(String(20), nullable=False)
    cpf_cnpj = Column(String(20), nullable=True)
    endereco = Column(Text, nullable=True)
    data_cadastro = Column(Date, default=date.today)