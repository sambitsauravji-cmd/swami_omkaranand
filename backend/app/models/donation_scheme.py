import uuid
from datetime import date
from typing import TYPE_CHECKING, Optional

from sqlalchemy import BigInteger, CheckConstraint, ForeignKey, Index, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.base import Base
from app.models.enums import CURRENCY_CHECK, DonationSchemeStatus, sql_in
from app.models.mixins import TimestampMixin, UUIDPrimaryKeyMixin

if TYPE_CHECKING:
    from app.models.admin import Admin
    from app.models.donation import Donation
    from app.models.media import MediaAsset


class DonationScheme(UUIDPrimaryKeyMixin, TimestampMixin, Base):
    __tablename__ = "donation_schemes"

    title: Mapped[str] = mapped_column(String(255))
    slug: Mapped[str] = mapped_column(String(255), unique=True)
    description: Mapped[str | None] = mapped_column(Text)
    image_id: Mapped[uuid.UUID | None] = mapped_column(
        ForeignKey("media_assets.id", ondelete="SET NULL"), index=True
    )
    goal_amount_paise: Mapped[int | None] = mapped_column(BigInteger)  # NULL = no goal
    currency: Mapped[str] = mapped_column(String(3), server_default="INR")
    start_date: Mapped[date | None] = mapped_column()
    end_date: Mapped[date | None] = mapped_column()
    status: Mapped[str] = mapped_column(
        String(20), server_default=DonationSchemeStatus.DRAFT.value, index=True
    )
    created_by_admin_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("admins.id", ondelete="RESTRICT"), index=True
    )

    image: Mapped[Optional["MediaAsset"]] = relationship()
    created_by: Mapped["Admin"] = relationship(back_populates="donation_schemes")
    donations: Mapped[list["Donation"]] = relationship(back_populates="scheme", passive_deletes="all")

    __table_args__ = (
        CheckConstraint(sql_in("status", DonationSchemeStatus), name="status_valid"),
        CheckConstraint("goal_amount_paise IS NULL OR goal_amount_paise > 0", name="goal_positive"),
        CheckConstraint(
            "start_date IS NULL OR end_date IS NULL OR end_date >= start_date",
            name="end_date_not_before_start",
        ),
        CheckConstraint(CURRENCY_CHECK, name="currency_valid"),
        Index("ix_donation_schemes_created_at", "created_at"),
    )
