from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager

# Core
from app.core.config import settings
from app.db.database import engine, Base

# Routers
from app.api.routes.auth import router as auth_router
from app.api.routes.password_token import router as password_reset_router
from app.api.routes.stock import router as stock_router
from app.api.routes.service_orders import router as service_orders_router
from app.api.routes.products import router as products_router


# Models (necessários para o create_all reconhecer as tabelas)
from app.models.token_blacklist import TokenBlacklist  # noqa
from app.models.products import Produto  # noqa
from app.models.users import Usuario
from app.models.password_reset_token import PasswordResetToken  # noqa
from app.models.stock_movement import StockMovement  # noqa
from app.models.service_order import ServiceOrder  # noqa
from app.models.service_order_item import ServiceOrderItem  # noqa

@asynccontextmanager
async def lifespan(app: FastAPI):
    """Cria as tabelas no banco quando a aplicação inicia."""
    Base.metadata.create_all(bind=engine)
    yield


# Inicialização da aplicação
app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.VERSION,
    openapi_url=f"{settings.API_V1_STR}/openapi.json",
    lifespan=lifespan,
)

# Middleware CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Registro de routers
app.include_router(auth_router, prefix=settings.API_V1_STR)
app.include_router(password_reset_router, prefix=settings.API_V1_STR)
app.include_router(stock_router, prefix=settings.API_V1_STR)
app.include_router(service_orders_router, prefix=settings.API_V1_STR)
app.include_router(products_router, prefix=settings.API_V1_STR)

# Endpoints de health check
@app.get("/")
def root():
    return {
        "message": f"{settings.PROJECT_NAME} está rodando",
        "version": settings.VERSION,
    }


@app.get("/health")
def health_check():
    return {"status": "ok"}