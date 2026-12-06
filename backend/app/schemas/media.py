import uuid
from datetime import datetime

from app.models.enums import ContentStatus, MediaFileType
from app.schemas.common import ReadSchema, ShortText, WriteSchema


class MediaAssetCreate(WriteSchema):
    """Internal: built by the upload service after validating the file."""

    original_filename: str
    stored_filename: str
    file_path: str
    file_type: MediaFileType
    mime_type: str
    file_size: int
    alt_text: str | None = None


class MediaAssetUpdate(WriteSchema):
    alt_text: str | None = None


class MediaAssetRead(ReadSchema):
    id: uuid.UUID
    original_filename: str
    stored_filename: str
    file_path: str
    file_type: MediaFileType
    mime_type: str
    file_size: int
    alt_text: str | None
    created_at: datetime


class GalleryAlbumCreate(WriteSchema):
    title: ShortText
    description: str | None = None
    status: ContentStatus = ContentStatus.DRAFT


class GalleryAlbumUpdate(WriteSchema):
    title: ShortText | None = None
    description: str | None = None
    status: ContentStatus | None = None


class GalleryAlbumRead(ReadSchema):
    id: uuid.UUID
    title: str
    description: str | None
    status: ContentStatus
    created_at: datetime
    updated_at: datetime


class GalleryItemCreate(WriteSchema):
    album_id: uuid.UUID
    media_asset_id: uuid.UUID
    display_order: int = 0
    caption: str | None = None


class GalleryItemUpdate(WriteSchema):
    display_order: int | None = None
    caption: str | None = None


class GalleryItemRead(ReadSchema):
    id: uuid.UUID
    album_id: uuid.UUID
    media_asset_id: uuid.UUID
    display_order: int
    caption: str | None
    created_at: datetime
