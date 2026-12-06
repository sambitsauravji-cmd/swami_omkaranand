import uuid
from typing import TYPE_CHECKING, Optional

from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.base import Base
from app.models.mixins import ContentFieldsMixin, TimestampMixin, UUIDPrimaryKeyMixin, content_table_args

if TYPE_CHECKING:
    from app.models.admin import Admin
    from app.models.media import MediaAsset


class Article(UUIDPrimaryKeyMixin, ContentFieldsMixin, TimestampMixin, Base):
    __tablename__ = "articles"

    featured_image_id: Mapped[uuid.UUID | None] = mapped_column(
        ForeignKey("media_assets.id", ondelete="SET NULL"), index=True
    )
    author_admin_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("admins.id", ondelete="RESTRICT"), index=True
    )

    featured_image: Mapped[Optional["MediaAsset"]] = relationship()
    author: Mapped["Admin"] = relationship(back_populates="articles")

    __table_args__ = content_table_args("articles")
