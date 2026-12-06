from fastapi import APIRouter, Depends
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.schemas.health import DatabaseHealthResponse, HealthResponse
from app.services.health_service import is_database_available

router = APIRouter(prefix="/health", tags=["Health"])


@router.get("", response_model=HealthResponse, summary="Application health check")
def health() -> HealthResponse:
    return HealthResponse(status="healthy")


@router.get(
    "/database",
    response_model=DatabaseHealthResponse,
    summary="PostgreSQL connectivity check",
    responses={503: {"description": "Database unavailable"}},
)
def health_database(db: Session = Depends(get_db)):
    """Runs a real `SELECT 1` against PostgreSQL."""
    if is_database_available(db):
        return DatabaseHealthResponse(status="connected", database="postgresql")
    return JSONResponse(
        status_code=503,
        content={"status": "unavailable", "database": "postgresql"},
    )
