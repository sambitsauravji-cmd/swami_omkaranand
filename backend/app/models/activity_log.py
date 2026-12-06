import uuid
from typing import TYPE_CHECKING, Optional

from sqlalchemy import ForeignKey, Index, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.base import Base
from app.models.mixins import CreatedAtMixin, UUIDPrimaryKeyMixin

if TYPE_CHECKING:
    from app.models.admin import Admin


class AdminActivityLog(UUIDPrimaryKeyMixin, CreatedAtMixin, Base):
    """Append-only audit trail. Never store passwords or payment secrets here."""

    __tablename__ = "admin_activity_logs"

    # Nullable for system-initiated actions. RESTRICT: the responsible admin
    # can never be deleted out from under the log.
    admin_id: Mapped[uuid.UUID | None] = mapped_column(ForeignKey("admins.id", ondelete="RESTRICT"))
    # Snapshot of the admin's email at the time (emails can change later).
    admin_email: Mapped[str | None] = mapped_column(String(255))
    action: Mapped[str] = mapped_column(String(100))
    module: Mapped[str] = mapped_column(String(50))
    entity_type: Mapped[str | None] = mapped_column(String(100))
    entity_id: Mapped[uuid.UUID | None] = mapped_column()
    description: Mapped[str | None] = mapped_column(Text)
    ip_address: Mapped[str | None] = mapped_column(String(45))  # fits IPv6

    admin: Mapped[Optional["Admin"]] = relationship(back_populates="activity_logs")

    __table_args__ = (
        Index("ix_admin_activity_logs_admin_id_created_at", "admin_id", "created_at"),
        Index("ix_admin_activity_logs_created_at", "created_at"),
        Index("ix_admin_activity_logs_entity", "entity_type", "entity_id"),
    )
