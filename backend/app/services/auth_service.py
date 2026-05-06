from sqlalchemy.orm import Session
from app.models.usuario import Usuario
from app.core.security import create_access_token
from app.core.hash import verificar_senha, hash_senha
import secrets
from datetime import datetime, timedelta

class AuthService:
    def __init__(self, db: Session):
        self.db = db

    def authenticate_user(self, email: str, senha: str):
        usuario = self.db.query(Usuario).filter(Usuario.email == email).first()

        if not usuario:
            return None

        if not verificar_senha(senha, usuario.senha_hash):
            return None

        if usuario.status.value != "Ativo":
            return None

        return usuario

    def login(self, email: str, senha: str):
        usuario = self.authenticate_user(email, senha)

        if not usuario:
            return None

        access_token = create_access_token(data={"sub": str(usuario.id_usuario)})

        return {
            "access_token": access_token,
            "nome_usuario": usuario.nome,
            "perfil": usuario.perfil.value,
        }

    def recuperar_senha(self, email: str) -> bool:
        """Gera token de recuperação e salva no banco. Retorna True sempre (segurança)."""
        usuario = self.db.query(Usuario).filter(Usuario.email == email).first()
        if not usuario:
            return True  # não revela se o e-mail existe

        token = secrets.token_urlsafe(32)
        expiracao = datetime.utcnow() + timedelta(hours=2)

        usuario.token_recuperacao = token
        usuario.data_expiracao_token = expiracao
        self.db.commit()

        # TODO produção: enviar e-mail com link contendo o token
        # Link esperado: http://localhost:5173/redefinir-senha?token=<token>
        print(f"[RECUPERAÇÃO] Token para {email}: {token}")
        return True

    def redefinir_senha(self, token: str, nova_senha: str) -> bool:
        """Valida o token e redefine a senha do usuário."""
        usuario = self.db.query(Usuario).filter(
            Usuario.token_recuperacao == token
        ).first()

        if not usuario:
            return False

        if usuario.data_expiracao_token is None or usuario.data_expiracao_token < datetime.utcnow():
            return False

        usuario.senha_hash = hash_senha(nova_senha)
        usuario.token_recuperacao = None
        usuario.data_expiracao_token = None
        self.db.commit()
        return True