from sqlalchemy import Column, Integer, String, TIMESTAMP, func, Enum
from app.db.database import base
import enum

class UserProfile(enum.Enum):
    ADMIN = "Admin"
    TECHNICIAN = "Técnico"

class UserStatus(enum.Enum):
    ACTIVE = "Ativo"
    INACTIVE = "Inativo"
    BLOCKED = "Bloqueado"

class User(base):
    __tablename__ = "usuarios"
    
    id_usuario = Column(Integer, primary_key=True, index=True)
    nome = Column(String(100), nullable=False)
    email = Column(String(100), nullable=False, unique=True)
    senha_hash = Column(String(255), nullable=False)
    
    perfil = Column(
        Enum(UserProfile, name="enum_perfil_usuario",
             values_callable=lambda x: [e.value for e in x]),
        nullable=False
    )
    status = Column(
        Enum(UserStatus, name="enum_status_usuario",
             values_callable=lambda x: [e.value for e in x]),
        default=UserStatus.ACTIVE
    )
    
    token_recuperacao = Column(String(255), nullable=True)
    data_expiracao_token = Column(TIMESTAMP, nullable=True)
    data_criacao = Column(TIMESTAMP, server_default=func.now())