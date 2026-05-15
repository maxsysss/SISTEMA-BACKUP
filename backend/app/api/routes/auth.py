from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.db.database import get_db
from app.schemas.auth import LoginRequest, LoginResponse, PasswordRecoveryRequest, PasswordResetRequest
from app.services.auth_service import AuthService

router = APIRouter(prefix="/auth", tags=["Authentication"])

@router.post("/login", response_model=LoginResponse)
def login(
    request: LoginRequest,
    db: Session = Depends(get_db)
):
    service = AuthService(db)
    result = service.login(request.email, request.password)

    if not result:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password"
        )

    return LoginResponse(**result)

@router.post("/recover-password", status_code=status.HTTP_204_NO_CONTENT)
def recover_password(
    request: PasswordRecoveryRequest,
    db: Session = Depends(get_db)
):
    service = AuthService(db)
    service.recover_password(request.email)

@router.post("/reset-password", status_code=status.HTTP_204_NO_CONTENT)
def reset_password(
    request: PasswordResetRequest,
    db: Session = Depends(get_db)
):
    service = AuthService(db)
    ok = service.reset_password(request.token, request.password)

    if not ok:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid or expired token"
        )