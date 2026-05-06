from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.db.database import get_db
from app.schemas.auth import LoginRequest, LoginResponse, RecuperarSenhaRequest, RedefinirSenhaRequest
from app.services.auth_service import AuthService

router = APIRouter(prefix="/auth", tags=["Autenticação"])

@router.post("/login", response_model=LoginResponse)
def login(
    request: LoginRequest,
    db: Session = Depends(get_db)
):
    service = AuthService(db)
    result = service.login(request.email, request.senha)

    if not result:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Email ou senha inválidos"
        )

    return LoginResponse(**result)

@router.post("/recuperar-senha", status_code=status.HTTP_204_NO_CONTENT)
def recuperar_senha(
    request: RecuperarSenhaRequest,
    db: Session = Depends(get_db)
):
    """Gera token de recuperação de senha. Sempre retorna 204 por segurança."""
    service = AuthService(db)
    service.recuperar_senha(request.email)

@router.post("/redefinir-senha", status_code=status.HTTP_204_NO_CONTENT)
def redefinir_senha(
    request: RedefinirSenhaRequest,
    db: Session = Depends(get_db)
):
    """Redefine senha usando token de recuperação válido."""
    service = AuthService(db)
    ok = service.redefinir_senha(request.token, request.senha)

    if not ok:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Token inválido ou expirado"
        )