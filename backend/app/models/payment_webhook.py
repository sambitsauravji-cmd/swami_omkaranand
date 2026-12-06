from datetime import datetime

from sqlalchemy import CheckConstraint, Index, String, Text, UniqueConstraint
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column

from app.database.base import Base
from app.models.enums import WebhookProcessingStatus, sql_in
from app.models.mixins import CreatedAtMixin, UUIDPrimaryKeyMixin


class PaymentWebhookEvent(UUIDPrimaryKeyMixin, CreatedAtMixin, Base):
    """Raw gateway webhook log used for idempotency and reconciliation.

    The payload can contain donor/customer details: it must never be exposed
    through any public API.
    """

    __tablename__ = "payment_webhook_events"

    gateway: Mapped[str] = mapped_column(String(30))
    gateway_event_id: Mapped[str] = mapped_column(String(100))
    event_type: Mapped[str] = mapped_column(String(100))
    payload: Mapped[dict] = mapped_column(JSONB)
    processing_status: Mapped[str] = mapped_column(
        String(20), server_default=WebhookProcessingStatus.RECEIVED.value
    )
    processed_at: Mapped[datetime | None] = mapped_column()
    error_message: Mapped[str | None] = mapped_column(Text)  # non-sensitive failure note

    __table_args__ = (
        # The same event delivered twice hits this constraint: idempotency.
        UniqueConstraint("gateway", "gateway_event_id", name="uq_payment_webhook_events_event"),
        CheckConstraint(sql_in("processing_status", WebhookProcessingStatus), name="status_valid"),
        Index("ix_payment_webhook_events_status_created_at", "processing_status", "created_at"),
        Index("ix_payment_webhook_events_created_at", "created_at"),
    )
