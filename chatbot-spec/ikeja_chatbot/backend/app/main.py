import os

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .routers import ask, health, ingest


def create_app() -> FastAPI:
    app = FastAPI()
    # CORS configuration for local dev: allow the frontend dev server origin(s)
    allowed_origins = [
        os.environ.get("FRONTEND_ORIGIN", "http://127.0.0.1:5173"),
        "http://localhost:5173",
    ]
    app.add_middleware(
        CORSMiddleware,
        allow_origins=allowed_origins,
        allow_credentials=False,
        allow_methods=["GET", "POST", "OPTIONS"],
        allow_headers=["*"],
    )

    app.include_router(health.router, prefix="/api")
    app.include_router(ask.router, prefix="/api")
    app.include_router(ingest.router, prefix="/api")
    return app


app = create_app()
