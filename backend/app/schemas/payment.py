import uuid
from datetime import datetime

from pydantic import model_validator

from app.models.enums import PaymentStatus, WebhookProcessingStatus
from app.schemas.common import Currency, PositivePaise, ReadSchema, WriteSchema


class PaymentCreate(WriteSchema):
    """Internal (payment service). Exactly one target must be given."""

    registration_id: uuid.UUID | None = None
    donation_id: uuid.UUID | None = None
    gateway: str
    gateway_order_id: str | None = None
    amount_paise: PositivePaise
    currency: Currency = "INR"

    @model_validator(mode="after")
    def exactly_one_target(self):
        if (self.registration_id is None) == (self.donation_id is None):
            raise ValueError("Provide exactly one of registration_id or donation_id")
        return self


class PaymentUpdate(WriteSchema):
    gateway_payment_id: str | None = None
    gateway_signature_verified: bool | None = None
    status: PaymentStatus | None = None
    payment_method: str | None = None
    paid_at: datetime | None = None


class PaymentRead(ReadSchema):
    id: uuid.UUID
    registration_id: uuid.UUID | None
    donation_id: uuid.UUID | None
    gateway: str
    gateway_order_id: str | None
    gateway_payment_id: str | None
    gateway_signature_verified: bool
    amount_paise: int
    currency: str
    status: PaymentStatus
    payment_method: str | None
    paid_at: datetime | None
    created_at: datetime
    updated_at: datetime


class WebhookEventCreate(WriteSchema):
    gateway: str
    gateway_event_id: str
    event_type: str
    payload: dict


class WebhookEventUpdate(WriteSchema):
    processing_status: WebhookProcessingStatus
    processed_at: datetime | None = None
    error_message: str | None = None


class WebhookEventRead(ReadSchema):
    """Admin/internal only. `payload` is intentionally omitted."""

    id: uuid.UUID
    gateway: str
    gateway_event_id: str
    event_type: str
    processing_status: WebhookProcessingStatus
    processed_at: datetime | None
    created_at: datetime
