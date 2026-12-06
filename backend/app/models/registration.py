import uuid
from datetime import datetime
from typing import TYPE_CHECKING, Optional

from sqlalchemy import BigInteger, CheckConstraint, ForeignKey, Index, String, text
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.base import Base
from app.models.enums import CURRENCY_CHECK, RegistrationStatus, sql_in
from app.models.mixins import TimestampMixin, UUIDPrimaryKeyMixin

if TYPE_CHECKING:
    from app.models.batch import Batch
    from app.models.payment import Payment


class CourseRegistration(UUIDPrimaryKeyMixin, TimestampMixin, Base):
    """A visitor's registration AND booking for one batch (no separate bookings
    table: it would duplicate these columns).

    Visitor details are stored inline; there is no visitor account. A nullable
    `visitor_id` FK can be added later with one migration, without breaking this.
    """

    __tablename__ = "course_registrations"

    registration_number: Mapped[str] = mapped_column(String(32), unique=True)
    batch_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("batches.id", ondelete="RESTRICT"))
    full_name: Mapped[str] = mapped_column(String(150))
    # Stored lowercase (CHECK) so duplicate detection is case-insensitive.
    email: Mapped[str] = mapped_column(String(255), index=True)
    phone: Mapped[str] = mapped_column(String(20))
    additional_details: Mapped[Optional[dict]] = mapped_column(JSONB)
    # Snapshot of the fee when the visitor registered; later course/batch fee
    # edits never change what an existing registration owes.
    amount_due_paise: Mapped[int] = mapped_column(BigInteger)
    currency: Mapped[str] = mapped_column(String(3), server_default="INR")
    status: Mapped[str] = mapped_column(
        String(20), server_default=RegistrationStatus.PENDING_PAYMENT.value, index=True
    )
    reservation_expires_at: Mapped[datetime | None] = mapped_column()
    confirmed_at: Mapped[datetime | None] = mapped_column()
    cancelled_at: Mapped[datetime | None] = mapped_column()

    batch: Mapped["Batch"] = relationship(back_populates="registrations")
    # RESTRICT: payment history must never disappear with a registration.
    payments: Mapped[list["Payment"]] = relationship(
        back_populates="registration", passive_deletes="all"
    )

    __table_args__ = (
        CheckConstraint(sql_in("status", RegistrationStatus), name="status_valid"),
        CheckConstraint("amount_due_paise >= 0", name="amount_due_non_negative"),
        CheckConstraint(CURRENCY_CHECK, name="currency_valid"),
        CheckConstraint("email = lower(email)", name="email_lowercase"),
        CheckConstraint(
            "status <> 'pending_payment' OR reservation_expires_at IS NOT NULL",
            name="pending_requires_expiry",
        ),
        CheckConstraint(
            "status <> 'confirmed' OR confirmed_at IS NOT NULL", name="confirmed_requires_timestamp"
        ),
        CheckConstraint(
            "status <> 'cancelled' OR cancelled_at IS NOT NULL", name="cancelled_requires_timestamp"
        ),
        # One ACTIVE registration per visitor (email) per batch. Expired and
        # cancelled rows are exempt, so a visitor may register again later.
        Index(
            "uq_course_registrations_active_batch_email",
            "batch_id",
            "email",
            unique=True,
            postgresql_where=text("status IN ('pending_payment', 'confirmed')"),
        ),
        # Serves seat counting per batch (and the batch_id FK lookup).
        Index("ix_course_registrations_batch_id_status", "batch_id", "status"),
        # Tiny partial index for the "release expired reservations" sweep.
        Index(
            "ix_course_registrations_pending_expiry",
            "reservation_expires_at",
            postgresql_where=text("status = 'pending_payment'"),
        ),
        Index("ix_course_registrations_created_at", "created_at"),
    )
