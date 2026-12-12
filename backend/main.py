from pathlib import Path

from fastapi import FastAPI
from app.api.routes import router

app = FastAPI(title="CareerConnect")

app.include_router(router)


FRONTEND_DIR = Path(__file__).resolve().parent.parent / "frontend" / "dist"

if FRONTEND_DIR.is_dir():
    app.frontend("/", directory=FRONTEND_DIR)