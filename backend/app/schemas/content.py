"""Schemas shared by stories and articles (identical shape, one definition)."""
import uuid
from datetime import datetime

from pydantic import model_validator

from app.models.enums import ContentStatus
from app.schemas.common import ReadSchema, ShortText, Slug, WriteSchema


class ContentCreate(WriteSchema):
    title: ShortText
    slug: Slug
    short_description: str | None = None
    content: str
    featured_image_id: uuid.UUID | None = None
    status: ContentStatus = ContentStatus.DRAFT
    scheduled_publish_at: datetime | None = None
    # author_admin_id is taken from the logged-in admin by the service layer.


class ContentUpdate(WriteSchema):
    title: ShortText | None = None
    slug: Slug | None = None
    short_description: str | None = None
    content: str | None = None
    featured_image_id: uuid.UUID | None = None
    status: ContentStatus | None = None
    scheduled_publish_at: datetime | None = None


class ContentRead(ReadSchema):
    id: uuid.UUID
    title: str
    slug: str
    short_description: str | None
    content: str
    featured_image_id: uuid.UUID | None
    status: ContentStatus
    author_admin_id: uuid.UUID
    published_at: datetime | None
    scheduled_publish_at: datetime | None
    created_at: datetime
    updated_at: datetime


StoryCreate, StoryUpdate, StoryRead = ContentCreate, ContentUpdate, ContentRead
ArticleCreate, ArticleUpdate, ArticleRead = ContentCreate, ContentUpdate, ContentRead
