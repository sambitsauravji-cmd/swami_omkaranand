"""Test configuration.

Safety: tests that need PostgreSQL use TEST_DATABASE_URL only, and refuse to
run if it is missing "test" in its name or equals the development database.
"""
import os

# Allow the app to be imported on a machine/CI without a .env file.
os.environ.setdefault(
    "DATABASE_URL", "postgresql+psycopg://placeholder:placeholder@localhost:5432/placeholder"
)

import pytest  # noqa: E402
from fastapi.testclient import TestClient  # noqa: E402
from sqlalchemy import create_engine  # noqa: E402
from sqlalchemy.engine import make_url  # noqa: E402
from sqlalchemy.orm import sessionmaker  # noqa: E402

from app.config.settings import settings  # noqa: E402
from app.database.connection import get_db  # noqa: E402
from app.main import app  # noqa: E402


def _validated_test_url() -> str | None:
    test_url = settings.TEST_DATABASE_URL
    if not test_url:
        return None
    test_name = make_url(test_url).database or ""
    if test_url == settings.DATABASE_URL or "test" not in test_name.lower():
        pytest.exit(
            "Refusing to run: TEST_DATABASE_URL must differ from DATABASE_URL "
            "and its database name must contain 'test'.",
            returncode=2,
        )
    return test_url


@pytest.fixture()
def client():
    """Plain client; does not touch any database."""
    with TestClient(app) as c:
        yield c


@pytest.fixture()
def db_client():
    """Client wired to the separate TEST database. Skipped if not configured."""
    test_url = _validated_test_url()
    if not test_url:
        pytest.skip("TEST_DATABASE_URL not set; skipping real-database test")
    engine = create_engine(test_url, pool_pre_ping=True)
    TestSession = sessionmaker(bind=engine, autoflush=False)

    def override_get_db():
        db = TestSession()
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = override_get_db
    with TestClient(app) as c:
        yield c
    app.dependency_overrides.clear()
    engine.dispose()


@pytest.fixture()
def unreachable_db_client():
    """Client whose DB points at a closed port: a REAL connection failure."""
    engine = create_engine(
        "postgresql+psycopg://nobody:nopass@127.0.0.1:1/none",
        connect_args={"connect_timeout": 2},
    )
    TestSession = sessionmaker(bind=engine)

    def override_get_db():
        db = TestSession()
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = override_get_db
    with TestClient(app) as c:
        yield c
    app.dependency_overrides.clear()
    engine.dispose()
