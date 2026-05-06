from sqlalchemy import Column, Integer, String, TIMESTAMP, func, Enum
from app.db.database import Base
import enum

class PerfilUsuario(enum.Enum):
    ADMIN = "Admin"
    TECNICO = "Técnico"

class StatusUsuario(enum.Enum):
    ATIVO = "Ativo"
    INATIVO = "Inativo"
    BLOQUEADO = "Bloqueado"

class Usuario(Base):
    __tablename__ = "usuarios"
    
    id_usuario = Column(Integer, primary_key=True, index=True)
    nome = Column(String(100), nullable=False)
    email = Column(String(100), nullable=False, unique=True)
    senha_hash = Column(String(255), nullable=False)
    
    perfil = Column(
        Enum(PerfilUsuario, name="enum_perfil_usuario",
             values_callable=lambda x: [e.value for e in x]),  # ← aqui
        nullable=False
    )
    status = Column(
        Enum(StatusUsuario, name="enum_status_usuario",
             values_callable=lambda x: [e.value for e in x]),  # ← e aqui
        default=StatusUsuario.ATIVO
    )
    
    token_recuperacao = Column(String(255), nullable=True)
    data_expiracao_token = Column(TIMESTAMP, nullable=True)
    data_criacao = Column(TIMESTAMP, server_default=func.now())