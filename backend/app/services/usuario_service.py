from sqlalchemy.orm import Session
from fastapi import HTTPException, status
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
        # validação de email único
        #procura no banco
        usuario_existente = (
            db.query(Usuario)
            .filter(Usuario.email == dados.email)
            .first()
        )

        if usuario_existente and usuario_existente.id_usuario != usuario.id_usuario:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Email já está em uso"
            )

        usuario.email = dados.email

    db.commit()
    db.refresh(usuario)

    return usuario