import uuid
from typing import TYPE_CHECKING

from sqlalchemy import CheckConstraint, ForeignKey, Index, Integer, String, Text, UniqueConstraint, text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.base import Base
from app.models.enums import ContentStatus, sql_in
from app.models.mixins import CreatedAtMixin, TimestampMixin, UUIDPrimaryKeyMixin

if TYPE_CHECKING:
    from app.models.media import MediaAsset


class GalleryAlbum(UUIDPrimaryKeyMixin, TimestampMixin, Base):
    __tablename__ = "gallery_albums"

    title: Mapped[str] = mapped_column(String(255))
    description: Mapped[str | None] = mapped_column(Text)
    status: Mapped[str] = mapped_column(
        String(20), server_default=ContentStatus.DRAFT.value, index=True
    )

    # Deleting an album removes its item rows (not the media files/assets).
    items: Mapped[list["GalleryItem"]] = relationship(
        back_populates="album",
        cascade="all, delete-orphan",
        passive_deletes=True,
        order_by="GalleryItem.display_order",
    )

    __table_args__ = (CheckConstraint(sql_in("status", ContentStatus), name="status_valid"),)


class GalleryItem(UUIDPrimaryKeyMixin, CreatedAtMixin, Base):
    __tablename__ = "gallery_items"

    album_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("gallery_albums.id", ondelete="CASCADE"))
    # RESTRICT: a media asset that is in an album cannot be deleted accidentally.
    media_asset_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("media_assets.id", ondelete="RESTRICT"), index=True
    )
    display_order: Mapped[int] = mapped_column(Integer, default=0, server_default=text("0"))
    caption: Mapped[str | None] = mapped_column(String(500))

    album: Mapped["GalleryAlbum"] = relationship(back_populates="items")
    media_asset: Mapped["MediaAsset"] = relationship(back_populates="gallery_items")

    __table_args__ = (
        UniqueConstraint("album_id", "media_asset_id", name="uq_gallery_items_album_media"),
        CheckConstraint("display_order >= 0", name="display_order_non_negative"),
        # Serves "items of an album in order" (and the album_id FK lookup).
        Index("ix_gallery_items_album_id_display_order", "album_id", "display_order"),
    )
