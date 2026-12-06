import uuid
from datetime import datetime

from pydantic import Field

from app.schemas.common import ReadSchema, WriteSchema


class PermissionRead(ReadSchema):
    id: uuid.UUID
    name: str
    description: str | None
    module: str
    action: str


class RoleCreate(WriteSchema):
    name: str = Field(min_length=1, max_length=100)
    description: str | None = None
    permission_ids: list[uuid.UUID] = []


class RoleUpdate(WriteSchema):
    name: str | None = Field(default=None, min_length=1, max_length=100)
    description: str | None = None
    permission_ids: list[uuid.UUID] | None = None


class RoleRead(ReadSchema):
    id: uuid.UUID
    name: str
    description: str | None
    created_at: datetime
    updated_at: datetime


class RoleWithPermissionsRead(RoleRead):
    permissions: list[PermissionRead] = []
