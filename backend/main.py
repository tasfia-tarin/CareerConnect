from pathlib import Path

from fastapi import FastAPI
from app.api.routes import router
from app.core.database import engine
from app.models.job import Base
from app.api.job_routes import router as job_router
app = FastAPI(title="CareerConnect")

app.include_router(router)
app.include_router(job_router)
Base.metadata.create_all(bind=engine)


FRONTEND_DIR = Path(__file__).resolve().parent.parent / "frontend" / "dist"

if FRONTEND_DIR.is_dir():
    app.frontend("/", directory=FRONTEND_DIR)