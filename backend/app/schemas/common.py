"""Shared validation building blocks for all schemas."""
import re
from typing import Annotated

from pydantic import AfterValidator, BaseModel, ConfigDict, Field, StringConstraints

_EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


def _normalize_email(value: str) -> str:
    # The database CHECKs that stored emails are lowercase, so normalise here.
    value = value.strip().lower()
    if len(value) > 255 or not _EMAIL_RE.match(value):
        raise ValueError("Invalid email address")
    return value


Email = Annotated[str, AfterValidator(_normalize_email)]
Currency = Annotated[str, StringConstraints(pattern=r"^[A-Z]{3}$")]
Slug = Annotated[
    str,
    StringConstraints(min_length=1, max_length=255, pattern=r"^[a-z0-9]+(?:-[a-z0-9]+)*$"),
]
Paise = Annotated[int, Field(ge=0, description="Amount in paise (integer, never float)")]
PositivePaise = Annotated[int, Field(gt=0, description="Amount in paise (integer, never float)")]
ShortText = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=255)]


class ReadSchema(BaseModel):
    """Base for response schemas built from ORM objects."""

    model_config = ConfigDict(from_attributes=True)


class WriteSchema(BaseModel):
    """Base for create/update schemas: unknown fields are rejected, so a client
    cannot smuggle in server-managed fields such as `status` or `id`."""

    model_config = ConfigDict(extra="forbid")
