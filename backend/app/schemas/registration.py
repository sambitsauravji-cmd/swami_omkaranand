import uuid
from datetime import datetime

from app.models.enums import RegistrationStatus
from app.schemas.common import Email, ReadSchema, ShortText, WriteSchema


class RegistrationCreate(WriteSchema):
    """What a VISITOR submits. Number, fee snapshot, status and reservation
    expiry are set by the booking service, never by the client."""

    batch_id: uuid.UUID
    full_name: ShortText
    email: Email
    phone: str
    additional_details: dict | None = None


class RegistrationUpdate(WriteSchema):
    full_name: ShortText | None = None
    phone: str | None = None
    additional_details: dict | None = None


class RegistrationRead(ReadSchema):
    id: uuid.UUID
    registration_number: str
    batch_id: uuid.UUID
    full_name: str
    email: str
    phone: str
    additional_details: dict | None
    amount_due_paise: int
    currency: str
    status: RegistrationStatus
    reservation_expires_at: datetime | None
    confirmed_at: datetime | None
    cancelled_at: datetime | None
    created_at: datetime
    updated_at: datetime
