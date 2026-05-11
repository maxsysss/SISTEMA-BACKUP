from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
from app.api.routes.auth import router as auth_router
from app.models.token_blacklist import TokenBlacklist
from app.models.produtos import Produto  # noqa
from app.api.routes.password_token import router as password_reset_router
from app.models.usuarios import Usuario  # noqa
from app.models.password_reset_token import PasswordResetToken  # noqa

from app.core.config import settings
from app.db.database import engine, Base


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.VERSION,
    openapi_url=f"{settings.API_V1_STR}/openapi.json",
    lifespan=lifespan,
)
app.include_router(auth_router, prefix=settings.API_V1_STR)
app.include_router(password_reset_router, prefix=settings.API_V1_STR)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def root():
    return {"message": f"{settings.PROJECT_NAME} está rodando", "version": settings.VERSION}


@app.get("/health")
def health_check():
    return {"status": "ok"}
