"""Declarative Base for all SQLAlchemy models.

* The naming convention gives every constraint/index a predictable name, which
  makes Alembic migrations (especially drops/renames) reliable.
* type_annotation_map makes every `Mapped[datetime]` a TIMESTAMP WITH TIME ZONE.
  All timestamps are stored in UTC; display timezone is a presentation concern.
"""
import datetime

from sqlalchemy import DateTime, MetaData
from sqlalchemy.orm import DeclarativeBase

NAMING_CONVENTION = {
    "ix": "ix_%(column_0_label)s",
    "uq": "uq_%(table_name)s_%(column_0_name)s",
    "ck": "ck_%(table_name)s_%(constraint_name)s",
    "fk": "fk_%(table_name)s_%(column_0_name)s_%(referred_table_name)s",
    "pk": "pk_%(table_name)s",
}


class Base(DeclarativeBase):
    metadata = MetaData(naming_convention=NAMING_CONVENTION)
    type_annotation_map = {
        datetime.datetime: DateTime(timezone=True),
    }
