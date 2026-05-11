from sqlalchemy.orm import Session
from app.models.usuario import Usuario
from app.schemas.usuario import UsuarioUpdate


def atualizar_usuario(
    db: Session,
    usuario: Usuario,
    dados: UsuarioUpdate
) -> Usuario:
    
    if dados.nome is not None:
        usuario.nome = dados.nome

    if dados.email is not None:
        usuario.email = dados.email

    db.commit()
    db.refresh(usuario)

    return usuario