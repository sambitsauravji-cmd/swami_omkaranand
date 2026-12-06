import uuid
from datetime import date, datetime

from pydantic import model_validator

from app.models.enums import DonationSchemeStatus, DonationStatus, DonationType
from app.schemas.common import Currency, Email, PositivePaise, ReadSchema, ShortText, Slug, WriteSchema


class DonationSchemeCreate(WriteSchema):
    title: ShortText
    slug: Slug
    description: str | None = None
    image_id: uuid.UUID | None = None
    goal_amount_paise: PositivePaise | None = None
    currency: Currency = "INR"
    start_date: date | None = None
    end_date: date | None = None
    status: DonationSchemeStatus = DonationSchemeStatus.DRAFT

    @model_validator(mode="after")
    def check_dates(self):
        if self.start_date and self.end_date and self.end_date < self.start_date:
            raise ValueError("end_date must not be before start_date")
        return self


class DonationSchemeUpdate(WriteSchema):
    title: ShortText | None = None
    slug: Slug | None = None
    description: str | None = None
    image_id: uuid.UUID | None = None
    goal_amount_paise: PositivePaise | None = None
    start_date: date | None = None
    end_date: date | None = None
    status: DonationSchemeStatus | None = None


class DonationSchemeRead(ReadSchema):
    id: uuid.UUID
    title: str
    slug: str
    description: str | None
    image_id: uuid.UUID | None
    goal_amount_paise: int | None
    currency: str
    start_date: date | None
    end_date: date | None
    status: DonationSchemeStatus
    created_at: datetime
    updated_at: datetime


class DonationCreate(WriteSchema):
    """What a visitor submits. Number, status and receipt are server-managed."""

    donor_name: ShortText
    donor_email: Email
    donor_phone: str | None = None
    donation_type: DonationType
    donation_scheme_id: uuid.UUID | None = None
    amount_paise: PositivePaise
    currency: Currency = "INR"
    anonymous: bool = False

    @model_validator(mode="after")
    def type_matches_scheme(self):
        if self.donation_type == DonationType.GENERAL and self.donation_scheme_id is not None:
            raise ValueError("A general donation must not reference a scheme")
        if self.donation_type == DonationType.SCHEME and self.donation_scheme_id is None:
            raise ValueError("A scheme donation requires donation_scheme_id")
        return self


class DonationUpdate(WriteSchema):
    status: DonationStatus | None = None
    receipt_number: str | None = None


class DonationRead(ReadSchema):
    id: uuid.UUID
    donation_number: str
    donor_name: str
    donor_email: str
    donor_phone: str | None
    donation_type: DonationType
    donation_scheme_id: uuid.UUID | None
    amount_paise: int
    currency: str
    status: DonationStatus
    anonymous: bool
    receipt_number: str | None
    created_at: datetime
    updated_at: datetime


class PublicDonationRead(ReadSchema):
    """Safe for public pages: respects the donor's `anonymous` choice later."""

    donation_type: DonationType
    amount_paise: int
    anonymous: bool
    created_at: datetime
