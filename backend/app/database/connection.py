"""Database engine, session factory and the FastAPI session dependency."""
from collections.abc import Generator

from sqlalchemy import create_engine, text
from sqlalchemy.orm import Session, sessionmaker

from app.config.settings import settings

# create_engine is lazy: it does not open a connection until first use.
# pool_pre_ping discards dead connections (e.g. after a PostgreSQL restart).
engine = create_engine(settings.DATABASE_URL, pool_pre_ping=True)

SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)


def get_db() -> Generator[Session, None, None]:
    """FastAPI dependency: one session per request, always closed afterwards.

    Usage in a router:  db: Session = Depends(get_db)
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def check_database_connection(db: Session) -> bool:
    """Run a real query. Returns True only if PostgreSQL answered."""
    return db.execute(text("SELECT 1")).scalar() == 1


def dispose_engine() -> None:
    """Close all pooled connections (called on application shutdown)."""
    engine.dispose()
