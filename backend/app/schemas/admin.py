import uuid
from datetime import datetime

from pydantic import Field

from app.schemas.common import Email, ReadSchema, ShortText, WriteSchema


class AdminCreate(WriteSchema):
    full_name: ShortText
    email: Email
    # Plain password is accepted here ONLY so the (future) auth service can hash it.
    password: str = Field(min_length=8, max_length=128)
    role_ids: list[uuid.UUID] = []


class AdminUpdate(WriteSchema):
    full_name: ShortText | None = None
    is_active: bool | None = None
    role_ids: list[uuid.UUID] | None = None


class AdminRead(ReadSchema):
    """Deliberately has NO password_hash field."""

    id: uuid.UUID
    full_name: str
    email: str
    is_active: bool
    is_super_admin: bool
    last_login_at: datetime | None
    created_at: datetime
    updated_at: datetime
