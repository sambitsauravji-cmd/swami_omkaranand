import uuid
from datetime import date, datetime, time
from typing import TYPE_CHECKING

from sqlalchemy import BigInteger, CheckConstraint, ForeignKey, Index, Integer, String, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.base import Base
from app.models.enums import BatchStatus, sql_in
from app.models.mixins import TimestampMixin, UUIDPrimaryKeyMixin

if TYPE_CHECKING:
    from app.models.course import Course
    from app.models.registration import CourseRegistration


class Batch(UUIDPrimaryKeyMixin, TimestampMixin, Base):
    """A fixed-schedule run of a course.

    There is deliberately NO "available seats" column. Availability is derived:
        total_seats - COUNT(registrations that are 'confirmed' OR
                            ('pending_payment' AND reservation_expires_at > now()))
    so it can never disagree with the registrations table.
    """

    __tablename__ = "batches"

    course_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("courses.id", ondelete="RESTRICT"))
    batch_name: Mapped[str] = mapped_column(String(150))
    start_date: Mapped[date] = mapped_column()
    end_date: Mapped[date] = mapped_column()
    # Daily session window in `timezone` (not UTC): this is wall-clock schedule data.
    start_time: Mapped[time] = mapped_column()
    end_time: Mapped[time] = mapped_column()
    timezone: Mapped[str] = mapped_column(String(64), server_default="Asia/Kolkata")
    total_seats: Mapped[int] = mapped_column(Integer)
    # NULL means "use the course's default_fee_paise".
    fee_override_paise: Mapped[int | None] = mapped_column(BigInteger)
    registration_deadline: Mapped[datetime | None] = mapped_column()
    status: Mapped[str] = mapped_column(String(20), server_default=BatchStatus.DRAFT.value)

    course: Mapped["Course"] = relationship(back_populates="batches")
    registrations: Mapped[list["CourseRegistration"]] = relationship(
        back_populates="batch", passive_deletes="all"
    )

    __table_args__ = (
        UniqueConstraint("course_id", "batch_name", name="uq_batches_course_id_batch_name"),
        CheckConstraint(sql_in("status", BatchStatus), name="status_valid"),
        CheckConstraint("total_seats > 0", name="total_seats_positive"),
        CheckConstraint(
            "fee_override_paise IS NULL OR fee_override_paise >= 0", name="fee_override_non_negative"
        ),
        CheckConstraint("end_date >= start_date", name="end_date_not_before_start"),
        CheckConstraint("end_time > start_time", name="end_time_after_start_time"),
        CheckConstraint("length(trim(timezone)) > 0", name="timezone_not_empty"),
        # Serves: batches of a course filtered by status (also the course_id FK lookup).
        Index("ix_batches_course_id_status", "course_id", "status"),
        # Serves: "published upcoming batches" across all courses.
        Index("ix_batches_status_start_date", "status", "start_date"),
    )
