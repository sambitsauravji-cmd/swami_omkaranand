import uuid
from typing import TYPE_CHECKING, Optional

from sqlalchemy import BigInteger, CheckConstraint, ForeignKey, Index, String, false
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.base import Base
from app.models.enums import CURRENCY_CHECK, DonationStatus, DonationType, sql_in
from app.models.mixins import TimestampMixin, UUIDPrimaryKeyMixin

if TYPE_CHECKING:
    from app.models.donation_scheme import DonationScheme
    from app.models.payment import Payment


class Donation(UUIDPrimaryKeyMixin, TimestampMixin, Base):
    """A donation. Only a donation whose payment was verified by the backend
    may be marked 'successful' (enforced in the later payments module)."""

    __tablename__ = "donations"

    donation_number: Mapped[str] = mapped_column(String(32), unique=True)
    donor_name: Mapped[str] = mapped_column(String(150))
    donor_email: Mapped[str] = mapped_column(String(255), index=True)  # lowercase (CHECK)
    donor_phone: Mapped[str | None] = mapped_column(String(20))
    donation_type: Mapped[str] = mapped_column(String(20))
    # RESTRICT: schemes with donations cannot be deleted; close/archive them.
    donation_scheme_id: Mapped[uuid.UUID | None] = mapped_column(
        ForeignKey("donation_schemes.id", ondelete="RESTRICT")
    )
    amount_paise: Mapped[int] = mapped_column(BigInteger)
    currency: Mapped[str] = mapped_column(String(3), server_default="INR")
    status: Mapped[str] = mapped_column(
        String(20), server_default=DonationStatus.PENDING.value, index=True
    )
    # Hides the donor's name on public pages only; the record is kept in full.
    anonymous: Mapped[bool] = mapped_column(default=False, server_default=false())
    # Receipt reference only. No tax-exemption claims are made by the database.
    receipt_number: Mapped[str | None] = mapped_column(String(50), unique=True)

    scheme: Mapped[Optional["DonationScheme"]] = relationship(back_populates="donations")
    payments: Mapped[list["Payment"]] = relationship(
        back_populates="donation", passive_deletes="all"
    )

    __table_args__ = (
        CheckConstraint(sql_in("donation_type", DonationType), name="type_valid"),
        CheckConstraint(sql_in("status", DonationStatus), name="status_valid"),
        CheckConstraint("amount_paise > 0", name="amount_positive"),
        CheckConstraint(CURRENCY_CHECK, name="currency_valid"),
        CheckConstraint("donor_email = lower(donor_email)", name="donor_email_lowercase"),
        # general <=> no scheme ; scheme <=> scheme reference present.
        CheckConstraint(
            "(donation_type = 'general' AND donation_scheme_id IS NULL) OR "
            "(donation_type = 'scheme' AND donation_scheme_id IS NOT NULL)",
            name="type_matches_scheme",
        ),
        # Serves per-scheme totals (and the donation_scheme_id FK lookup).
        Index("ix_donations_donation_scheme_id_status", "donation_scheme_id", "status"),
        Index("ix_donations_created_at", "created_at"),
    )
