"""Roles, permissions and the two association tables (RBAC data only)."""
from typing import TYPE_CHECKING

from sqlalchemy import (
    CheckConstraint, Column, DateTime, ForeignKey, Index, String, Table, Text,
    UniqueConstraint, Uuid, func,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.base import Base
from app.models.mixins import TimestampMixin, UUIDPrimaryKeyMixin

if TYPE_CHECKING:
    from app.models.admin import Admin

# Many-to-many: an admin can hold several roles. Deleting an admin removes the
# assignment; deleting a role that is still assigned is blocked (RESTRICT).
admin_roles = Table(
    "admin_roles",
    Base.metadata,
    Column("admin_id", Uuid, ForeignKey("admins.id", ondelete="CASCADE"), primary_key=True),
    Column("role_id", Uuid, ForeignKey("roles.id", ondelete="RESTRICT"), primary_key=True),
    Column("assigned_at", DateTime(timezone=True), server_default=func.now(), nullable=False),
    # PK (admin_id, role_id) already serves "roles of an admin"; this serves
    # the reverse lookup "admins holding a role".
    Index("ix_admin_roles_role_id", "role_id"),
)

# Many-to-many: a role bundles permissions; either side may be deleted freely.
role_permissions = Table(
    "role_permissions",
    Base.metadata,
    Column("role_id", Uuid, ForeignKey("roles.id", ondelete="CASCADE"), primary_key=True),
    Column(
        "permission_id", Uuid, ForeignKey("permissions.id", ondelete="CASCADE"), primary_key=True
    ),
    Column("created_at", DateTime(timezone=True), server_default=func.now(), nullable=False),
    Index("ix_role_permissions_permission_id", "permission_id"),
)


class Role(UUIDPrimaryKeyMixin, TimestampMixin, Base):
    __tablename__ = "roles"

    name: Mapped[str] = mapped_column(String(100), unique=True)
    description: Mapped[str | None] = mapped_column(Text)

    permissions: Mapped[list["Permission"]] = relationship(
        secondary=role_permissions, back_populates="roles"
    )
    admins: Mapped[list["Admin"]] = relationship(secondary=admin_roles, back_populates="roles")


class Permission(UUIDPrimaryKeyMixin, Base):
    """Reference data, e.g. name='articles.create' (module='articles', action='create')."""

    __tablename__ = "permissions"

    name: Mapped[str] = mapped_column(String(100), unique=True)
    description: Mapped[str | None] = mapped_column(Text)
    module: Mapped[str] = mapped_column(String(50))
    action: Mapped[str] = mapped_column(String(50))

    roles: Mapped[list["Role"]] = relationship(
        secondary=role_permissions, back_populates="permissions"
    )

    __table_args__ = (
        UniqueConstraint("module", "action", name="uq_permissions_module_action"),
        CheckConstraint("name = module || '.' || action", name="name_matches_module_action"),
        Index("ix_permissions_module", "module"),
    )
