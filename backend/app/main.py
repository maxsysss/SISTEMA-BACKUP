from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from app.api.routes import auth, usuarios
from app.core.config import settings
from app.core.dependencies import get_current_user

app = FastAPI(title="Assistência Técnica API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Rotas públicas
app.include_router(auth.router, prefix="/api/v1")

# Rotas privadas
app.include_router(
    usuarios.router,
    prefix="/api/v1", #v[número] versão da implementação
    dependencies=[Depends(get_current_user)]
)

@app.get("/")
async def root():
    return {"message": "API Assistência Técnica"}

@app.get("/health")
async def health_check():
    return {"status": "ok"}