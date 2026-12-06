"""Alembic environment: uses the app's Base metadata and settings."""
from logging.config import fileConfig

from alembic import context
from sqlalchemy import create_engine, pool

from app.config.settings import settings
from app.database.base import Base

# Importing the models package registers every model on Base.metadata so that
# `alembic revision --autogenerate` can see them (none exist yet in Step 2).
import app.models  # noqa: F401

config = context.config
if config.config_file_name is not None:
    fileConfig(config.config_file_name, disable_existing_loggers=False)

target_metadata = Base.metadata


def get_url() -> str:
    # Tests inject the TEST database URL via config.attributes["url"].
    # Otherwise the URL comes from .env (never from alembic.ini).
    return config.attributes.get("url") or settings.DATABASE_URL


def run_migrations_offline() -> None:
    context.configure(
        url=get_url(),
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
        compare_type=True,
    )
    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online() -> None:
    connectable = create_engine(get_url(), poolclass=pool.NullPool)
    with connectable.connect() as connection:
        context.configure(
            connection=connection,
            target_metadata=target_metadata,
            compare_type=True,
        )
        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
