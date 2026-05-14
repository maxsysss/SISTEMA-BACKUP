from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session
from datetime import datetime
from jose import JWTError, jwt

from app.db.database import get_db
from app.models.token_blacklist import TokenBlacklist
from app.core.config import settings

router = APIRouter(prefix="/auth", tags=["auth"])
security = HTTPBearer(auto_error=False)  

def decode_and_validate_token(token: str) -> dict:
    """Valida estrutura, assinatura e expiração do JWT"""
    try:
        payload = jwt.decode(
            token,
            settings.SECRET_KEY,
            algorithms=[settings.ALGORITHM]
        )
        return payload
    except JWTError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token inválido ou expirado",
            headers={"WWW-Authenticate": "Bearer"}
        )

@router.post("/logout", status_code=status.HTTP_200_OK)
def logout(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: Session = Depends(get_db)
):
  
    if not credentials:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token não fornecido",
            headers={"WWW-Authenticate": "Bearer"}
        )
    
    token = credentials.credentials
    
    
    decode_and_validate_token(token)
    
   
    already_invalid = db.query(TokenBlacklist).filter(
        TokenBlacklist.token == token
    ).first()

    if already_invalid:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Token já foi invalidado"
        )

   
    blacklisted = TokenBlacklist(token=token, invalidated_at=datetime.utcnow())
    db.add(blacklisted)
    db.commit()

    return {"message": "Logout realizado com sucesso"}