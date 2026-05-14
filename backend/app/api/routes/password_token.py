from fastapi import APIRouter, Depends, status
from pydantic import BaseModel, EmailStr
from sqlalchemy.orm import Session
from datetime import datetime, timedelta
import secrets

from app.db.database import get_db
from app.models.usuarios import Usuario
from app.models.password_reset_token import PasswordResetToken

router = APIRouter(prefix="/auth", tags=["auth"])

class EsqueciSenhaRequest(BaseModel):
    email: EmailStr

@router.post("/esqueci-senha", status_code=status.HTTP_200_OK)
def esqueci_senha(
    payload: EsqueciSenhaRequest,
    db: Session = Depends(get_db)
):
    usuario = db.query(Usuario).filter(Usuario.email == payload.email).first()
    
    if not usuario:
        return {"message": "Se o e-mail estiver cadastrado, você receberá um link de redefinição"}
    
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
    
    return {
        "message": "Se o e-mail estiver cadastrado, você receberá um link de redefinição",
        "token_debug": token
    }