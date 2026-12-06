"""FastAPI application entry point.

Run with:  uvicorn app.main:app --reload
"""
import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException as StarletteHTTPException

from app.config.settings import settings
from app.database.connection import dispose_engine
from app.routers import health
from app.schemas.health import RootResponse

logging.basicConfig(
    level=logging.DEBUG if settings.DEBUG else logging.INFO,
    format="%(asctime)s %(levelname)s %(name)s: %(message)s",
)
logger = logging.getLogger("app")

API_VERSION = "1.0.0"

TAGS_METADATA = [
    {"name": "Root", "description": "API root information."},
    {"name": "Health", "description": "Application and database health checks."},
]


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup. The DB is deliberately NOT required here: the app should start
    # and report the problem via /health/database instead of crashing.
    logger.info("Starting %s (%s)", settings.APP_NAME, settings.APP_ENV)
    yield
    # Shutdown
    dispose_engine()
    logger.info("Shutdown complete")


app = FastAPI(
    title=settings.APP_NAME,
    description=(
        "Centralized REST API for the Spiritual Guru website platform. "
        "Serves both the visitor website and the admin website."
    ),
    version=API_VERSION,
    openapi_tags=TAGS_METADATA,
    docs_url="/docs",
    redoc_url="/redoc",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins_list,
    allow_credentials=True,  # needed later for HTTP-only auth cookies
    allow_methods=["GET", "POST", "PUT", "PATCH", "DELETE", "OPTIONS"],
    allow_headers=["Content-Type", "Authorization"],
)


# ---------- Centralized error handling (consistent JSON, no internals) ----------
@app.exception_handler(StarletteHTTPException)
async def http_exception_handler(request: Request, exc: StarletteHTTPException):
    return JSONResponse(
        status_code=exc.status_code,
        content={"status": "error", "detail": exc.detail},
        headers=getattr(exc, "headers", None),
    )


@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    errors = [
        {"field": ".".join(str(p) for p in e["loc"]), "message": e["msg"]}
        for e in exc.errors()
    ]
    return JSONResponse(
        status_code=422,
        content={"status": "error", "detail": "Validation failed", "errors": errors},
    )


@app.exception_handler(Exception)
async def unhandled_exception_handler(request: Request, exc: Exception):
    logger.exception("Unhandled error on %s %s", request.method, request.url.path)
    return JSONResponse(
        status_code=500,
        content={"status": "error", "detail": "Internal server error"},
    )


# ---------- Routes ----------
@app.get("/", response_model=RootResponse, tags=["Root"], summary="API root")
def root() -> RootResponse:
    return RootResponse(message=settings.APP_NAME + " API", status="running")


app.include_router(health.router, prefix=settings.API_V1_PREFIX)
