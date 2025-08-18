
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.v1 import router as v1_router
from app.core.settings import settings
from app.core.logging import setup_logging

setup_logging()

app = FastAPI(title="builder-assistant-gateway", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/healthz")
def health():
    return {"status": "ok", "env": settings.env}

@app.get("/")
def root():
    return {"hello": "world"}

app.include_router(v1_router)
