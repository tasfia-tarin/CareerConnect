from pathlib import Path

from fastapi import FastAPI

from app.api.routes import router
from app.api.job_routes import router as job_router
from app.api.auth_routes import router as auth_router

from app.core.database import engine, Base

# Import models so SQLAlchemy can register their tables
from app.models.job import Job
from app.models.user import User


app = FastAPI(title="CareerConnect")

app.include_router(router)
app.include_router(job_router)
app.include_router(auth_router)

# Create database tables
Base.metadata.create_all(bind=engine)


FRONTEND_DIR = Path(__file__).resolve().parent.parent / "frontend" / "dist"

if FRONTEND_DIR.is_dir():
    app.frontend("/", directory=FRONTEND_DIR)