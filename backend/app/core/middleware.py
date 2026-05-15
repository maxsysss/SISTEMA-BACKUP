from fastapi import Request
from fastapi.responses import JSONResponse
from jose import jwt, JWTError
from app.core.config import settings

PUBLIC_ROUTES = [
    "/api/v1/auth/login",
    "/api/v1/auth/recover-password",
    "/api/v1/auth/reset-password",
    "/health",
    "/",
    "/docs",
    "/openapi.json",
    "/redoc"    
]

async def authentication_middleware(request: Request, call_next):
    if request.url.path in PUBLIC_ROUTES:
        return await call_next(request)

    token = request.headers.get("Authorization", "")
    if not token.startswith("Bearer "):
        return JSONResponse(status_code=401, content={"detail": "Token not provided"})

    try:
        jwt.decode(
            token.split(" ")[1],
            settings.SECRET_KEY,
            algorithms=[settings.ALGORITHM]
        )
    except JWTError:
        return JSONResponse(status_code=401, content={"detail": "Invalid or expired token"})

    return await call_next(request)