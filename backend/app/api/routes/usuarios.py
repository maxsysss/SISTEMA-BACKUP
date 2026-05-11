from fastapi import APIRouter, Depends
from app.core.dependencies import get_current_user
from app.models.usuario import Usuario
from app.schemas.usuario import UsuarioResponse, UsuarioUpdate
from sqlalchemy.orm import Session
from app.db.database import get_db
from app.services.usuario_service import atualizar_usuario

router = APIRouter(prefix="/usuarios", tags=["Usuários"])
""" 
#SUBSTITUÍDO pela nova rota - NR1

@router.get("/perfil")
def get_me(current_user: Usuario = Depends(get_current_user)):
    return {
        "id": current_user.id_usuario,
        "nome": current_user.nome,
        "email": current_user.email,
        "perfil": current_user.perfil.value if hasattr(current_user.perfil, 'value') else current_user.perfil,
        "status": current_user.status,
        "data_criacao": current_user.data_criacao.strftime("%d/%m/%Y %H:%M") if current_user.data_criacao else None
    }
"""    
#NR1 - nova rota 
@router.get("/perfil", response_model=UsuarioResponse)  # 👈 ALTERADO
def get_perfil(current_user: Usuario = Depends(get_current_user)):
    return current_user 

#atualiza nome e e-mail do usuário
@router.put("/perfil", response_model=UsuarioResponse)
def atualizar_perfil(
    dados: UsuarioUpdate,
    current_user: Usuario = Depends(get_current_user),
    db: Session = Depends(get_db)
    ):
    usuario_atualizado = atualizar_usuario(db, current_user, dados)
    return usuario_atualizado   
    