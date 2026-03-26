from fastapi import FastAPI

from app.api.routes.health import router as health_router
from app.api.routes.upload import router as upload_router

def create_app() -> FastAPI:
    app = FastAPI(
        title="FastAPI RAG PDF API",
        version="0.1.0",
        description="API minimale pour construire un pipeline RAG sur PDF."
    )

    app.include_router(health_router)
    app.include_router(upload_router)

    return app


app = create_app()