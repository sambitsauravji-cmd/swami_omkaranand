import uuid
from typing import Optional

from sqlalchemy import CheckConstraint, ForeignKey, String, Text, true
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.base import Base
from app.models.media import MediaAsset
from app.models.mixins import TimestampMixin, UUIDPrimaryKeyMixin


class GuruProfile(UUIDPrimaryKeyMixin, TimestampMixin, Base):
    """The single Guru profile. Content is entered by an administrator;
    nothing here is pre-populated."""

    __tablename__ = "guru_profiles"

    # Single-row guarantee: this column must be TRUE (CHECK) and UNIQUE, so a
    # second row would violate uniqueness. Update the existing row instead.
    is_primary: Mapped[bool] = mapped_column(default=True, server_default=true(), unique=True)

    full_name: Mapped[str] = mapped_column(String(150))
    display_name: Mapped[str | None] = mapped_column(String(150))
    short_bio: Mapped[str | None] = mapped_column(String(500))
    biography: Mapped[str | None] = mapped_column(Text)
    introduction: Mapped[str | None] = mapped_column(Text)
    profile_image_id: Mapped[uuid.UUID | None] = mapped_column(
        ForeignKey("media_assets.id", ondelete="SET NULL"), index=True
    )
    contact_email: Mapped[str | None] = mapped_column(String(255))
    contact_phone: Mapped[str | None] = mapped_column(String(30))
    address: Mapped[str | None] = mapped_column(Text)
    website_url: Mapped[str | None] = mapped_column(String(500))

    profile_image: Mapped[Optional["MediaAsset"]] = relationship()

    __table_args__ = (CheckConstraint("is_primary IS TRUE", name="single_primary_profile"),)
