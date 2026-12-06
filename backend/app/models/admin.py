"""Administrator accounts. Authentication logic is NOT implemented in this step."""
from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import CheckConstraint, String, false, true
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.base import Base
from app.models.mixins import TimestampMixin, UUIDPrimaryKeyMixin
from app.models.role import admin_roles

if TYPE_CHECKING:
    from app.models.activity_log import AdminActivityLog
    from app.models.article import Article
    from app.models.course import Course
    from app.models.donation_scheme import DonationScheme
    from app.models.media import MediaAsset
    from app.models.role import Role
    from app.models.story import Story


class Admin(UUIDPrimaryKeyMixin, TimestampMixin, Base):
    __tablename__ = "admins"

    full_name: Mapped[str] = mapped_column(String(150))
    # Always stored lowercase (CHECK below) so the plain UNIQUE is case-insensitive.
    email: Mapped[str] = mapped_column(String(255), unique=True)
    # Argon2/bcrypt hash only. Never plain text. Never returned by any schema.
    password_hash: Mapped[str] = mapped_column(String(255))
    # Admins are deactivated, never hard-deleted (history references them).
    is_active: Mapped[bool] = mapped_column(default=True, server_default=true())
    is_super_admin: Mapped[bool] = mapped_column(default=False, server_default=false())
    last_login_at: Mapped[datetime | None] = mapped_column()

    roles: Mapped[list["Role"]] = relationship(secondary=admin_roles, back_populates="admins")

    # RESTRICT in the database: an admin who authored/uploaded/logged anything
    # cannot be deleted. passive_deletes="all" stops the ORM from nulling FKs.
    activity_logs: Mapped[list["AdminActivityLog"]] = relationship(
        back_populates="admin", passive_deletes="all"
    )
    media_assets: Mapped[list["MediaAsset"]] = relationship(
        back_populates="uploaded_by", passive_deletes="all"
    )
    stories: Mapped[list["Story"]] = relationship(back_populates="author", passive_deletes="all")
    articles: Mapped[list["Article"]] = relationship(
        back_populates="author", passive_deletes="all"
    )
    courses: Mapped[list["Course"]] = relationship(
        back_populates="created_by", passive_deletes="all"
    )
    donation_schemes: Mapped[list["DonationScheme"]] = relationship(
        back_populates="created_by", passive_deletes="all"
    )

    __table_args__ = (CheckConstraint("email = lower(email)", name="email_lowercase"),)
