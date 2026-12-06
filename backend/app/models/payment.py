import uuid
from datetime import datetime
from typing import TYPE_CHECKING, Optional

from sqlalchemy import BigInteger, CheckConstraint, ForeignKey, Index, String, UniqueConstraint, false, text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.base import Base
from app.models.enums import CURRENCY_CHECK, PaymentStatus, sql_in
from app.models.mixins import TimestampMixin, UUIDPrimaryKeyMixin

if TYPE_CHECKING:
    from app.models.donation import Donation
    from app.models.registration import CourseRegistration


class Payment(UUIDPrimaryKeyMixin, TimestampMixin, Base):
    """One payment ATTEMPT. A registration or donation may have many attempts.
    Never stores card data or gateway secrets."""

    __tablename__ = "payments"

    registration_id: Mapped[uuid.UUID | None] = mapped_column(
        ForeignKey("course_registrations.id", ondelete="RESTRICT")
    )
    donation_id: Mapped[uuid.UUID | None] = mapped_column(
        ForeignKey("donations.id", ondelete="RESTRICT")
    )
    gateway: Mapped[str] = mapped_column(String(30))
    gateway_order_id: Mapped[str | None] = mapped_column(String(100))
    gateway_payment_id: Mapped[str | None] = mapped_column(String(100))
    gateway_signature_verified: Mapped[bool] = mapped_column(default=False, server_default=false())
    amount_paise: Mapped[int] = mapped_column(BigInteger)
    currency: Mapped[str] = mapped_column(String(3), server_default="INR")
    status: Mapped[str] = mapped_column(
        String(30), server_default=PaymentStatus.CREATED.value, index=True
    )
    payment_method: Mapped[str | None] = mapped_column(String(50))
    paid_at: Mapped[datetime | None] = mapped_column()

    registration: Mapped[Optional["CourseRegistration"]] = relationship(back_populates="payments")
    donation: Mapped[Optional["Donation"]] = relationship(back_populates="payments")

    __table_args__ = (
        # Exactly one target: registration XOR donation.
        CheckConstraint(
            "(registration_id IS NOT NULL) <> (donation_id IS NOT NULL)",
            name="exactly_one_target",
        ),
        CheckConstraint(sql_in("status", PaymentStatus), name="status_valid"),
        CheckConstraint("amount_paise > 0", name="amount_positive"),
        CheckConstraint(CURRENCY_CHECK, name="currency_valid"),
        CheckConstraint(
            "status NOT IN ('successful', 'refunded', 'partially_refunded') OR paid_at IS NOT NULL",
            name="paid_requires_paid_at",
        ),
        # NULLs are distinct in PostgreSQL, so attempts without ids yet are fine.
        UniqueConstraint("gateway", "gateway_order_id", name="uq_payments_gateway_order_id"),
        UniqueConstraint("gateway", "gateway_payment_id", name="uq_payments_gateway_payment_id"),
        # Partial FK indexes: each row only has one of the two targets.
        Index(
            "ix_payments_registration_id",
            "registration_id",
            postgresql_where=text("registration_id IS NOT NULL"),
        ),
        Index(
            "ix_payments_donation_id",
            "donation_id",
            postgresql_where=text("donation_id IS NOT NULL"),
        ),
        # Duplicate-processing guard: at most ONE successful payment per target.
        Index(
            "uq_payments_one_successful_per_registration",
            "registration_id",
            unique=True,
            postgresql_where=text("status = 'successful' AND registration_id IS NOT NULL"),
        ),
        Index(
            "uq_payments_one_successful_per_donation",
            "donation_id",
            unique=True,
            postgresql_where=text("status = 'successful' AND donation_id IS NOT NULL"),
        ),
        Index("ix_payments_created_at", "created_at"),
    )
