"""Small helpers that build valid rows so each test only states what it tests."""
import uuid
from datetime import date, datetime, time, timedelta, timezone

from app.models import (
    Admin, Batch, Course, CourseRegistration, Donation, DonationScheme, MediaAsset, Payment,
)


def uid() -> str:
    return uuid.uuid4().hex[:10]


def make_admin(session, **kw) -> Admin:
    obj = Admin(
        full_name=kw.pop("full_name", "Test Admin"),
        email=kw.pop("email", f"admin-{uid()}@example.com"),
        password_hash="placeholder-not-a-real-hash",
        **kw,
    )
    session.add(obj)
    session.flush()
    return obj


def make_media(session, admin, **kw) -> MediaAsset:
    obj = MediaAsset(
        original_filename=kw.pop("original_filename", "photo.jpg"),
        stored_filename=kw.pop("stored_filename", f"{uid()}.jpg"),
        file_path="uploads/test/photo.jpg",
        file_type="image",
        mime_type="image/jpeg",
        file_size=1234,
        uploaded_by_admin_id=admin.id,
        **kw,
    )
    session.add(obj)
    session.flush()
    return obj


def make_course(session, admin, **kw) -> Course:
    obj = Course(
        title="Test Course",
        slug=kw.pop("slug", f"course-{uid()}"),
        default_fee_paise=kw.pop("default_fee_paise", 50000),
        created_by_admin_id=admin.id,
        **kw,
    )
    session.add(obj)
    session.flush()
    return obj


def batch_kwargs(**kw) -> dict:
    base = dict(
        batch_name=f"Batch {uid()}",
        start_date=date(2027, 1, 10),
        end_date=date(2027, 1, 12),
        start_time=time(9, 0),
        end_time=time(11, 0),
        total_seats=20,
    )
    base.update(kw)
    return base


def make_batch(session, course, **kw) -> Batch:
    obj = Batch(course_id=course.id, **batch_kwargs(**kw))
    session.add(obj)
    session.flush()
    return obj


def registration_kwargs(batch, **kw) -> dict:
    base = dict(
        registration_number=f"REG-{uid()}",
        batch_id=batch.id,
        full_name="Test Visitor",
        email=f"visitor-{uid()}@example.com",
        phone="9999999999",
        amount_due_paise=25000,
        status="pending_payment",
        reservation_expires_at=datetime.now(timezone.utc) + timedelta(minutes=15),
    )
    base.update(kw)
    return base


def make_registration(session, batch, **kw) -> CourseRegistration:
    obj = CourseRegistration(**registration_kwargs(batch, **kw))
    session.add(obj)
    session.flush()
    return obj


def make_scheme(session, admin, **kw) -> DonationScheme:
    obj = DonationScheme(
        title="Test Scheme", slug=kw.pop("slug", f"scheme-{uid()}"),
        created_by_admin_id=admin.id, **kw,
    )
    session.add(obj)
    session.flush()
    return obj


def donation_kwargs(**kw) -> dict:
    base = dict(
        donation_number=f"DON-{uid()}", donor_name="Test Donor",
        donor_email=f"donor-{uid()}@example.com", donation_type="general", amount_paise=10000,
    )
    base.update(kw)
    return base


def make_donation(session, **kw) -> Donation:
    obj = Donation(**donation_kwargs(**kw))
    session.add(obj)
    session.flush()
    return obj


def payment_kwargs(**kw) -> dict:
    base = dict(gateway="razorpay", gateway_order_id=f"order_{uid()}", amount_paise=25000)
    base.update(kw)
    return base


def make_payment(session, **kw) -> Payment:
    obj = Payment(**payment_kwargs(**kw))
    session.add(obj)
    session.flush()
    return obj
