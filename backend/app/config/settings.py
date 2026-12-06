"""Application settings, loaded from environment variables / backend/.env.

Nothing sensitive is hardcoded here. Pydantic validates values at startup, so a
missing or malformed DATABASE_URL fails immediately with a clear message.
"""
from functools import lru_cache
from pathlib import Path
from typing import Literal

from pydantic import field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict

# backend/.env, resolved from this file so it works from any working directory.
ENV_FILE = Path(__file__).resolve().parents[2] / ".env"


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=ENV_FILE,
        env_file_encoding="utf-8",
        extra="ignore",
    )

    APP_NAME: str = "Spiritual Guru Platform"
    APP_ENV: Literal["development", "testing", "production"] = "development"
    DEBUG: bool = False

    DATABASE_URL: str
    TEST_DATABASE_URL: str | None = None

    API_V1_PREFIX: str = "/api/v1"

    # Comma-separated in .env. Kept as a string on purpose: pydantic-settings
    # would otherwise expect JSON for list fields.
    CORS_ORIGINS: str = "http://127.0.0.1:5500,http://127.0.0.1:5501"

    @field_validator("DATABASE_URL", "TEST_DATABASE_URL")
    @classmethod
    def must_be_postgresql(cls, value: str | None) -> str | None:
        # Project rule: PostgreSQL only (no SQLite substitution).
        if value is not None and not value.startswith("postgresql"):
            raise ValueError("Database URLs must use PostgreSQL (postgresql+psycopg://...)")
        return value

    @field_validator("API_V1_PREFIX")
    @classmethod
    def normalise_prefix(cls, value: str) -> str:
        value = "/" + value.strip("/")
        return value

    @property
    def cors_origins_list(self) -> list[str]:
        return [o.strip() for o in self.CORS_ORIGINS.split(",") if o.strip()]


@lru_cache
def get_settings() -> Settings:
    return Settings()


settings = get_settings()
