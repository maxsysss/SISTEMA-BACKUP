from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel, EmailStr, Field
from sqlalchemy.orm import Session
from datetime import datetime, timedelta
import secrets

from app.db.database import get_db
from app.models.usuarios import Usuario
from app.models.password_reset_token import PasswordResetToken
from app.services.email_service import enviar_email_reset_senha
from app.core.security import hash_senha

router = APIRouter(prefix="/auth", tags=["auth"])


class ForgotPasswordRequest(BaseModel):
    email: EmailStr


class ResetPasswordRequest(BaseModel):
    token: str
    new_password: str = Field(..., min_length=8, description="Password with at least 8 characters")


@router.post("/forgot-password", status_code=status.HTTP_200_OK)
def forgot_password(
    payload: ForgotPasswordRequest,
    db: Session = Depends(get_db)
):
    usuario = db.query(Usuario).filter(Usuario.email == payload.email).first()
    
    default_message = {
        "message": "If the email is registered, you will receive a password reset link"
    }
    
    if not usuario:
        return default_message
    
    token = secrets.token_urlsafe(48)
    expires_at = datetime.utcnow() + timedelta(hours=1)
    
    reset_token = PasswordResetToken(
        token=token,
        usuario_id=usuario.id,
        expires_at=expires_at,
        used=False
    )
    db.add(reset_token)
    db.commit()
    
    enviar_email_reset_senha(
        email_destino=usuario.email,
        token=token,
        nome_usuario=usuario.nome
    )
    
    return default_message


@router.post("/reset-password", status_code=status.HTTP_200_OK)
def reset_password(
    payload: ResetPasswordRequest,
    db: Session = Depends(get_db)
):
    reset_token = db.query(PasswordResetToken).filter(
        PasswordResetToken.token == payload.token
    ).first()
    
    if not reset_token:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid token"
        )
    
    if reset_token.used:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Token has already been used"
        )
    
    if reset_token.expires_at < datetime.utcnow():
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Token expired. Please request a new password reset"
        )
    
    usuario = db.query(Usuario).filter(Usuario.id == reset_token.usuario_id).first()
    if not usuario:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    
    usuario.senha_hash = hash_senha(payload.new_password)
    reset_token.used = True
    
    db.commit()
    
    return {"message": "Password reset successfully"}