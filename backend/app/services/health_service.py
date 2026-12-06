"""Health-check business logic (kept out of the route handler)."""
import logging

from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from app.database.connection import check_database_connection

logger = logging.getLogger(__name__)


def is_database_available(db: Session) -> bool:
    try:
        return check_database_connection(db)
    except SQLAlchemyError as exc:
        # Log only the exception class: messages can contain host/user details.
        logger.error("Database health check failed: %s", type(exc).__name__)
        return False
