from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from starlette.middleware.base import BaseHTTPMiddleware
from app.api.routes import auth, users, clients
from app.core.config import settings
from app.core.dependencies import get_current_user
from app.core.middleware import authentication_middleware

app = FastAPI(title="Technical Support API", version="1.0.0")

app.add_middleware(BaseHTTPMiddleware, dispatch=authentication_middleware)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Public routes
app.include_router(auth.router, prefix="/api/v1")

# Private routes
app.include_router(
    users.router,
    prefix="/api/v1",  # v[number] API version
    dependencies=[Depends(get_current_user)]
)

app.include_router(
    clients.router,
    prefix="/api/v1",
    dependencies=[Depends(get_current_user)]
)

@app.get("/")
async def root():
    return {"message": "Technical Support API"}

@app.get("/health")
async def health_check():
    return {"status": "ok"}