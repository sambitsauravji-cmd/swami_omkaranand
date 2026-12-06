import uuid
from typing import TYPE_CHECKING

from sqlalchemy import BigInteger, CheckConstraint, ForeignKey, Index, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.base import Base
from app.models.enums import MediaFileType, sql_in
from app.models.mixins import CreatedAtMixin, UUIDPrimaryKeyMixin

if TYPE_CHECKING:
    from app.models.admin import Admin
    from app.models.gallery import GalleryItem


class MediaAsset(UUIDPrimaryKeyMixin, CreatedAtMixin, Base):
    """Metadata for a file on disk. The binary is NEVER stored in PostgreSQL."""

    __tablename__ = "media_assets"

    original_filename: Mapped[str] = mapped_column(String(255))
    stored_filename: Mapped[str] = mapped_column(String(255), unique=True)
    file_path: Mapped[str] = mapped_column(String(500))
    file_type: Mapped[str] = mapped_column(String(20))
    mime_type: Mapped[str] = mapped_column(String(100))
    file_size: Mapped[int] = mapped_column(BigInteger)  # bytes
    alt_text: Mapped[str | None] = mapped_column(String(255))
    uploaded_by_admin_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("admins.id", ondelete="RESTRICT"), index=True
    )

    uploaded_by: Mapped["Admin"] = relationship(back_populates="media_assets")
    gallery_items: Mapped[list["GalleryItem"]] = relationship(
        back_populates="media_asset", passive_deletes="all"
    )

    __table_args__ = (
        CheckConstraint(sql_in("file_type", MediaFileType), name="file_type_valid"),
        CheckConstraint("file_size >= 0", name="file_size_non_negative"),
        Index("ix_media_assets_created_at", "created_at"),
    )
