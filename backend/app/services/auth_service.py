from sqlalchemy.orm import Session
from app.models.user import User
from app.core.security import create_access_token
from app.core.hash import verify_password, hash_password
import secrets
from datetime import datetime, timedelta

class AuthService:
    def __init__(self, db: Session):
        self.db = db

    def authenticate_user(self, email: str, password: str):
        user = self.db.query(User).filter(User.email == email).first()

        if not user:
            return None

        if not verify_password(password, user.senha_hash):
            return None

        if user.status.value != "Ativo":
            return None

        return user

    def login(self, email: str, password: str):
        user = self.authenticate_user(email, password)

        if not user:
            return None

        access_token = create_access_token(data={"sub": str(user.id_usuario)})

        return {
            "access_token": access_token,
            "nome_usuario": user.nome,
            "perfil": user.perfil.value,
        }

    def recover_password(self, email: str) -> bool:
        user = self.db.query(User).filter(User.email == email).first()
        if not user:
            return True

        token = secrets.token_urlsafe(32)
        expiration = datetime.utcnow() + timedelta(hours=2)

        user.token_recuperacao = token
        user.data_expiracao_token = expiration
        self.db.commit()

        print(f"[RECOVERY] Token for {email}: {token}")
        return True

    def reset_password(self, token: str, new_password: str) -> bool:
        user = self.db.query(User).filter(
            User.token_recuperacao == token
        ).first()

        if not user:
            return False

        if user.data_expiracao_token is None or user.data_expiracao_token < datetime.utcnow():
            return False

        user.senha_hash = hash_password(new_password)
        user.token_recuperacao = None
        user.data_expiracao_token = None
        self.db.commit()
        return True