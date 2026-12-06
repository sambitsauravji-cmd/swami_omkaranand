import uuid
from datetime import datetime

from app.schemas.common import Email, ReadSchema, ShortText, WriteSchema


class GuruProfileCreate(WriteSchema):
    full_name: ShortText
    display_name: str | None = None
    short_bio: str | None = None
    biography: str | None = None
    introduction: str | None = None
    profile_image_id: uuid.UUID | None = None
    contact_email: Email | None = None
    contact_phone: str | None = None
    address: str | None = None
    website_url: str | None = None


class GuruProfileUpdate(WriteSchema):
    full_name: ShortText | None = None
    display_name: str | None = None
    short_bio: str | None = None
    biography: str | None = None
    introduction: str | None = None
    profile_image_id: uuid.UUID | None = None
    contact_email: Email | None = None
    contact_phone: str | None = None
    address: str | None = None
    website_url: str | None = None


class GuruProfileRead(ReadSchema):
    id: uuid.UUID
    full_name: str
    display_name: str | None
    short_bio: str | None
    biography: str | None
    introduction: str | None
    profile_image_id: uuid.UUID | None
    contact_email: str | None
    contact_phone: str | None
    address: str | None
    website_url: str | None
    updated_at: datetime
