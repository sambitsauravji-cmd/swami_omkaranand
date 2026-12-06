"""Allowed values for status/type columns.

In the database these are plain VARCHAR columns guarded by CHECK constraints
(not native PostgreSQL ENUM types): adding a value later is a simple
constraint change instead of an `ALTER TYPE` migration.
"""
from enum import StrEnum


class ContentStatus(StrEnum):
    """Stories, articles, gallery albums and courses."""
    DRAFT = "draft"
    PUBLISHED = "published"
    ARCHIVED = "archived"


class BatchStatus(StrEnum):
    DRAFT = "draft"
    PUBLISHED = "published"
    COMPLETED = "completed"
    CANCELLED = "cancelled"


class RegistrationStatus(StrEnum):
    PENDING_PAYMENT = "pending_payment"
    CONFIRMED = "confirmed"
    EXPIRED = "expired"
    CANCELLED = "cancelled"


class PaymentStatus(StrEnum):
    CREATED = "created"
    PENDING = "pending"
    SUCCESSFUL = "successful"
    FAILED = "failed"
    REFUNDED = "refunded"
    PARTIALLY_REFUNDED = "partially_refunded"


class DonationType(StrEnum):
    GENERAL = "general"
    SCHEME = "scheme"


class DonationStatus(StrEnum):
    PENDING = "pending"
    SUCCESSFUL = "successful"
    FAILED = "failed"
    REFUNDED = "refunded"


class DonationSchemeStatus(StrEnum):
    DRAFT = "draft"
    ACTIVE = "active"
    CLOSED = "closed"
    ARCHIVED = "archived"


class WebhookProcessingStatus(StrEnum):
    RECEIVED = "received"
    PROCESSED = "processed"
    FAILED = "failed"
    IGNORED = "ignored"


class MediaFileType(StrEnum):
    IMAGE = "image"
    DOCUMENT = "document"
    OTHER = "other"


def sql_in(column: str, enum_cls: type[StrEnum]) -> str:
    """Build the SQL text for `column IN ('a', 'b', ...)` from an enum."""
    values = ", ".join(f"'{member.value}'" for member in enum_cls)
    return f"{column} IN ({values})"


# Reused CHECK expression: ISO-4217-style 3-letter uppercase currency code.
CURRENCY_CHECK = "currency ~ '^[A-Z]{3}$'"
