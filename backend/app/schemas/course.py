import uuid
from datetime import date, datetime, time

from pydantic import Field, model_validator

from app.models.enums import BatchStatus, ContentStatus
from app.schemas.common import Currency, Paise, ReadSchema, ShortText, Slug, WriteSchema


class CourseCreate(WriteSchema):
    title: ShortText
    slug: Slug
    short_description: str | None = None
    description: str | None = None
    course_image_id: uuid.UUID | None = None
    default_fee_paise: Paise = 0
    currency: Currency = "INR"
    duration_description: str | None = None
    status: ContentStatus = ContentStatus.DRAFT


class CourseUpdate(WriteSchema):
    title: ShortText | None = None
    slug: Slug | None = None
    short_description: str | None = None
    description: str | None = None
    course_image_id: uuid.UUID | None = None
    default_fee_paise: Paise | None = None
    currency: Currency | None = None
    duration_description: str | None = None
    status: ContentStatus | None = None


class CourseRead(ReadSchema):
    id: uuid.UUID
    title: str
    slug: str
    short_description: str | None
    description: str | None
    course_image_id: uuid.UUID | None
    default_fee_paise: int
    currency: str
    duration_description: str | None
    status: ContentStatus
    created_at: datetime
    updated_at: datetime


class BatchCreate(WriteSchema):
    course_id: uuid.UUID
    batch_name: ShortText
    start_date: date
    end_date: date
    start_time: time
    end_time: time
    timezone: str = "Asia/Kolkata"
    total_seats: int = Field(gt=0)
    fee_override_paise: Paise | None = None
    registration_deadline: datetime | None = None
    status: BatchStatus = BatchStatus.DRAFT

    @model_validator(mode="after")
    def check_schedule(self):
        if self.end_date < self.start_date:
            raise ValueError("end_date must not be before start_date")
        if self.end_time <= self.start_time:
            raise ValueError("end_time must be after start_time")
        return self


class BatchUpdate(WriteSchema):
    batch_name: ShortText | None = None
    start_date: date | None = None
    end_date: date | None = None
    start_time: time | None = None
    end_time: time | None = None
    timezone: str | None = None
    total_seats: int | None = Field(default=None, gt=0)
    fee_override_paise: Paise | None = None
    registration_deadline: datetime | None = None
    status: BatchStatus | None = None


class BatchRead(ReadSchema):
    id: uuid.UUID
    course_id: uuid.UUID
    batch_name: str
    start_date: date
    end_date: date
    start_time: time
    end_time: time
    timezone: str
    total_seats: int
    fee_override_paise: int | None
    registration_deadline: datetime | None
    status: BatchStatus
    created_at: datetime
    updated_at: datetime
