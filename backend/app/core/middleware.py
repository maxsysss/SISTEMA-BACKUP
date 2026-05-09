from fastapi import Request
from fastapi.responses import JSONResponse
from jose import jwt, JWTError
from app.core.config import settings

# Rotas que não exigem token
ROTAS_PUBLICAS = [
    "/api/v1/auth/login",
    "/api/v1/auth/recuperar-senha",
    "/api/v1/auth/redefinir-senha",
    "/health",
    "/",
    "/docs",
    "/openapi.json",
    "/redoc"    
]

async def middleware_autenticacao(request: Request, call_next):
    if request.url.path in ROTAS_PUBLICAS:
        return await call_next(request)

    token = request.headers.get("Authorization", "")
    if not token.startswith("Bearer "):
        return JSONResponse(status_code=401, content={"detail": "Token não fornecido"})

    try:
        jwt.decode(
            token.split(" ")[1],
            settings.SECRET_KEY,
            algorithms=[settings.ALGORITHM]
        )
    except JWTError:
        return JSONResponse(status_code=401, content={"detail": "Token inválido ou expirado"})

    return await call_next(request)