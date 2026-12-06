import uuid
from datetime import datetime

from app.schemas.common import ReadSchema, WriteSchema


class ActivityLogCreate(WriteSchema):
    """Internal use by the backend. Never put secrets in `description`."""

    admin_id: uuid.UUID | None = None
    action: str
    module: str
    entity_type: str | None = None
    entity_id: uuid.UUID | None = None
    description: str | None = None
    ip_address: str | None = None


class ActivityLogRead(ReadSchema):
    id: uuid.UUID
    admin_id: uuid.UUID | None
    admin_email: str | None
    action: str
    module: str
    entity_type: str | None
    entity_id: uuid.UUID | None
    description: str | None
    ip_address: str | None
    created_at: datetime
