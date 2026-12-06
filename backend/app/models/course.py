import uuid
from typing import TYPE_CHECKING, Optional

from sqlalchemy import BigInteger, CheckConstraint, ForeignKey, Index, String, Text, text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.base import Base
from app.models.enums import CURRENCY_CHECK, ContentStatus, sql_in
from app.models.mixins import TimestampMixin, UUIDPrimaryKeyMixin

if TYPE_CHECKING:
    from app.models.admin import Admin
    from app.models.batch import Batch
    from app.models.media import MediaAsset


class Course(UUIDPrimaryKeyMixin, TimestampMixin, Base):
    """A course offering. Its *course* status (draft/published/archived) is
    independent of the status of each of its batches."""

    __tablename__ = "courses"

    title: Mapped[str] = mapped_column(String(255))
    slug: Mapped[str] = mapped_column(String(255), unique=True)
    short_description: Mapped[str | None] = mapped_column(String(500))
    description: Mapped[str | None] = mapped_column(Text)
    course_image_id: Mapped[uuid.UUID | None] = mapped_column(
        ForeignKey("media_assets.id", ondelete="SET NULL"), index=True
    )
    default_fee_paise: Mapped[int] = mapped_column(BigInteger, server_default=text("0"))
    currency: Mapped[str] = mapped_column(String(3), server_default="INR")
    duration_description: Mapped[str | None] = mapped_column(String(255))
    status: Mapped[str] = mapped_column(
        String(20), server_default=ContentStatus.DRAFT.value, index=True
    )
    created_by_admin_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("admins.id", ondelete="RESTRICT"), index=True
    )

    course_image: Mapped[Optional["MediaAsset"]] = relationship()
    created_by: Mapped["Admin"] = relationship(back_populates="courses")
    # RESTRICT: a course with batches cannot be deleted; archive it instead.
    batches: Mapped[list["Batch"]] = relationship(back_populates="course", passive_deletes="all")

    __table_args__ = (
        CheckConstraint(sql_in("status", ContentStatus), name="status_valid"),
        CheckConstraint("default_fee_paise >= 0", name="default_fee_non_negative"),
        CheckConstraint(CURRENCY_CHECK, name="currency_valid"),
        Index("ix_courses_created_at", "created_at"),
    )
