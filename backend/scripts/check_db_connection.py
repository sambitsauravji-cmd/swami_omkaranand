"""Verify the real PostgreSQL connection with an actual query.

Run from the backend/ folder:  python scripts/check_db_connection.py
Never prints the password.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from sqlalchemy import text  # noqa: E402
from sqlalchemy.engine import make_url  # noqa: E402
from sqlalchemy.exc import SQLAlchemyError  # noqa: E402

from app.config.settings import settings  # noqa: E402
from app.database.connection import engine  # noqa: E402

url = make_url(settings.DATABASE_URL)
print(f"Target: {url.host}:{url.port}/{url.database} as user '{url.username}'")

try:
    with engine.connect() as conn:
        print("SELECT 1 ->", conn.execute(text("SELECT 1")).scalar())
        print("Server:", conn.execute(text("SELECT version()")).scalar())
    print("RESULT: CONNECTED")
except SQLAlchemyError as exc:
    print("RESULT: FAILED -", type(exc).__name__)
    print("Hints: is PostgreSQL running? does the database exist? are the .env credentials right?")
    sys.exit(1)
