from fastapi import APIRouter, HTTPException

from app.core.database import test_db_connection

router = APIRouter(prefix="/api", tags=["General"])


@router.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@router.get("/hello")
def hello(name: str = "World") -> dict[str, str]:
    return {"message": f"Hello, {name}!"}


@router.get("/db-test")
def db_test() -> dict[str, str]:
    try:
        test_db_connection()
        return {"status": "success", "message": "Supabase connected successfully!"}
    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Database connection failed.",
        )