"""Database model & constraint tests. They run against the TEST database,
built by the real Alembic migration (see `migrated_engine` in conftest.py)."""
import uuid
from datetime import date, datetime, time, timezone

import pytest
from alembic.autogenerate import compare_metadata
from alembic.migration import MigrationContext
from sqlalchemy import inspect, select
from sqlalchemy.exc import IntegrityError

from app.database.base import Base
from app.database.seed import seed_reference_data
from app.models import (
    Admin, Article, Batch, Course, CourseRegistration, Donation, DonationScheme, GalleryAlbum,
    GalleryItem, GuruProfile, MediaAsset, Payment, PaymentWebhookEvent, Permission, Role, Story,
)
from tests.factories import (
    batch_kwargs, donation_kwargs, make_admin, make_batch, make_course, make_donation,
    make_media, make_payment, make_registration, make_scheme, payment_kwargs, registration_kwargs,
    uid,
)

EXPECTED_TABLES = {
    "admins", "roles", "permissions", "admin_roles", "role_permissions", "admin_activity_logs",
    "guru_profiles", "stories", "articles", "media_assets", "gallery_albums", "gallery_items",
    "courses", "batches", "course_registrations", "payments", "payment_webhook_events",
    "donation_schemes", "donations",
}


def assert_rejected(session, *objects, delete=None):
    """The database must refuse this change (savepoint keeps the test session usable)."""
    with pytest.raises(IntegrityError):
        with session.begin_nested():
            if delete is not None:
                session.delete(delete)
            session.add_all(objects)


# ------------------------- 15. migration -------------------------
def test_migration_created_all_expected_tables(migrated_engine):
    tables = set(inspect(migrated_engine).get_table_names()) - {"alembic_version"}
    assert tables == EXPECTED_TABLES


def test_models_and_database_have_no_differences(migrated_engine):
    with migrated_engine.connect() as conn:
        ctx = MigrationContext.configure(conn, opts={"compare_type": True})
        assert compare_metadata(ctx, Base.metadata) == []


# ------------------------- 1-2. administrators -------------------------
def test_create_admin_uses_uuid_timestamps_and_defaults(session):
    admin = make_admin(session)
    session.refresh(admin)
    assert isinstance(admin.id, uuid.UUID)
    assert admin.is_active is True and admin.is_super_admin is False
    assert admin.created_at.tzinfo is not None and admin.updated_at is not None
    assert admin.last_login_at is None


def test_admin_email_must_be_unique_and_lowercase(session):
    make_admin(session, email="same@example.com")
    assert_rejected(session, Admin(full_name="Dup", email="same@example.com", password_hash="x"))
    assert_rejected(session, Admin(full_name="Upper", email="MiXed@Example.com", password_hash="x"))


# ------------------------- 3. roles & permissions -------------------------
def test_role_permission_and_admin_role_relationships(session):
    p1 = Permission(name="articles.create", module="articles", action="create")
    p2 = Permission(name="articles.update", module="articles", action="update")
    r1, r2 = Role(name=f"R1-{uid()}"), Role(name=f"R2-{uid()}")
    r1.permissions.extend([p1, p2])
    admin = make_admin(session)
    admin.roles.extend([r1, r2])
    session.add_all([p1, p2, r1, r2])
    session.flush()
    session.expire_all()
    assert {p.name for p in r1.permissions} == {"articles.create", "articles.update"}
    assert len(admin.roles) == 2 and admin in r1.admins
    assert r1 in p1.roles


def test_permission_name_must_match_module_and_action(session):
    assert_rejected(session, Permission(name="wrong.name", module="articles", action="create"))
    session.add(Permission(name="x.y", module="x", action="y"))
    session.flush()
    assert_rejected(session, Permission(name="x.y", module="x", action="y"))


# ------------------------- 4. guru profile -------------------------
def test_only_one_guru_profile_can_exist(session):
    profile = GuruProfile(full_name="Swamiji")
    session.add(profile)
    session.flush()
    assert_rejected(session, GuruProfile(full_name="Second Profile"))
    profile.biography = "Updated text"  # updating the one profile is fine
    session.flush()


# ------------------------- 5. stories & articles -------------------------
@pytest.mark.parametrize("model", [Story, Article])
def test_content_slug_unique_and_status_rules(session, model):
    admin = make_admin(session)
    base = dict(title="T", content="body", author_admin_id=admin.id)
    session.add(model(slug="my-slug", **base))
    session.flush()
    assert_rejected(session, model(slug="my-slug", **base))
    assert_rejected(session, model(slug=f"s-{uid()}", status="bogus", **base))
    # published content must carry a publication timestamp
    assert_rejected(session, model(slug=f"s-{uid()}", status="published", **base))
    ok = model(
        slug=f"s-{uid()}", status="published", published_at=datetime.now(timezone.utc), **base
    )
    session.add(ok)
    session.flush()


def test_story_and_article_may_share_a_slug(session):
    admin = make_admin(session)
    session.add_all([
        Story(title="A", slug="shared", content="x", author_admin_id=admin.id),
        Article(title="A", slug="shared", content="x", author_admin_id=admin.id),
    ])
    session.flush()
    assert admin.stories and admin.articles


# ------------------------- 6-7. courses & batches -------------------------
def test_course_has_many_batches(session):
    admin = make_admin(session)
    course = make_course(session, admin)
    b1, b2 = make_batch(session, course), make_batch(session, course)
    session.expire_all()
    assert {b.id for b in course.batches} == {b1.id, b2.id}
    assert b1.course is course and course.created_by is admin


def test_batch_unique_name_per_course(session):
    course = make_course(session, make_admin(session))
    make_batch(session, course, batch_name="Morning")
    assert_rejected(session, Batch(course_id=course.id, **batch_kwargs(batch_name="Morning")))


@pytest.mark.parametrize("bad", [
    {"total_seats": 0},
    {"total_seats": -5},
    {"fee_override_paise": -1},
    {"end_date": date(2027, 1, 1)},   # before start_date
    {"end_time": time(8, 0)},         # before start_time
])
def test_batch_check_constraints(session, bad):
    course = make_course(session, make_admin(session))
    assert_rejected(session, Batch(course_id=course.id, **batch_kwargs(**bad)))


def test_negative_course_fee_rejected(session):
    admin = make_admin(session)
    assert_rejected(session, Course(title="X", slug=f"c-{uid()}", default_fee_paise=-1,
                               created_by_admin_id=admin.id))


# ------------------------- 8. registrations -------------------------
def test_registration_belongs_to_batch_and_has_defaults(session):
    batch = make_batch(session, make_course(session, make_admin(session)))
    reg = make_registration(session, batch)
    session.expire_all()
    assert reg.batch is batch and batch.registrations == [reg]
    assert reg.currency == "INR" and reg.amount_due_paise == 25000


def test_registration_number_unique_and_status_rules(session):
    batch = make_batch(session, make_course(session, make_admin(session)))
    make_registration(session, batch, registration_number="REG-1")
    assert_rejected(session, CourseRegistration(**registration_kwargs(batch, registration_number="REG-1")))
    assert_rejected(session, CourseRegistration(**registration_kwargs(batch, status="bogus")))
    assert_rejected(session, CourseRegistration(**registration_kwargs(batch, amount_due_paise=-1)))
    # pending needs an expiry; confirmed needs confirmed_at
    assert_rejected(session, CourseRegistration(**registration_kwargs(batch, reservation_expires_at=None)))
    assert_rejected(session, CourseRegistration(**registration_kwargs(batch, status="confirmed")))


def test_no_duplicate_active_registration_for_same_visitor_and_batch(session):
    batch = make_batch(session, make_course(session, make_admin(session)))
    first = make_registration(session, batch, email="dup@example.com")
    assert_rejected(session, CourseRegistration(**registration_kwargs(batch, email="dup@example.com")))
    # once the first expires, the same visitor may register again
    first.status = "expired"
    session.flush()
    make_registration(session, batch, email="dup@example.com")


# ------------------------- 9-10. payments -------------------------
def test_multiple_payment_attempts_for_one_registration(session):
    batch = make_batch(session, make_course(session, make_admin(session)))
    reg = make_registration(session, batch)
    make_payment(session, registration_id=reg.id, status="failed")
    make_payment(session, registration_id=reg.id, status="created")
    session.expire_all()
    assert len(reg.payments) == 2


def test_payment_must_have_exactly_one_target(session):
    batch = make_batch(session, make_course(session, make_admin(session)))
    reg, don = make_registration(session, batch), make_donation(session)
    assert_rejected(session, Payment(**payment_kwargs(registration_id=reg.id, donation_id=don.id)))
    assert_rejected(session, Payment(**payment_kwargs()))  # neither
    make_payment(session, donation_id=don.id)               # exactly one: fine


def test_payment_amount_status_and_gateway_uniqueness(session):
    don = make_donation(session)
    assert_rejected(session, Payment(**payment_kwargs(donation_id=don.id, amount_paise=0)))
    assert_rejected(session, Payment(**payment_kwargs(donation_id=don.id, status="bogus")))
    make_payment(session, donation_id=don.id, gateway_order_id="order_X")
    assert_rejected(session, Payment(**payment_kwargs(donation_id=don.id, gateway_order_id="order_X")))
    # same id on a different gateway is allowed
    make_payment(session, donation_id=don.id, gateway="other", gateway_order_id="order_X")


def test_only_one_successful_payment_per_target(session):
    now = datetime.now(timezone.utc)
    don = make_donation(session)
    make_payment(session, donation_id=don.id, status="successful", paid_at=now)
    assert_rejected(session, Payment(**payment_kwargs(donation_id=don.id, status="successful", paid_at=now)))
    # a successful payment must record when it was paid
    assert_rejected(session, Payment(**payment_kwargs(donation_id=make_donation(session).id, status="successful")))


def test_webhook_event_is_idempotent_per_gateway(session):
    session.add(PaymentWebhookEvent(gateway="razorpay", gateway_event_id="evt_1",
                                    event_type="payment.captured", payload={"a": 1}))
    session.flush()
    assert_rejected(session, PaymentWebhookEvent(gateway="razorpay", gateway_event_id="evt_1",
                                                 event_type="payment.captured", payload={}))
    session.add(PaymentWebhookEvent(gateway="other", gateway_event_id="evt_1",
                                    event_type="x", payload={}))
    session.flush()


# ------------------------- 11-12. donations -------------------------
def test_scheme_has_many_donations(session):
    scheme = make_scheme(session, make_admin(session))
    d1 = make_donation(session, donation_type="scheme", donation_scheme_id=scheme.id)
    d2 = make_donation(session, donation_type="scheme", donation_scheme_id=scheme.id)
    session.expire_all()
    assert {d.id for d in scheme.donations} == {d1.id, d2.id}
    assert d1.scheme is scheme


def test_donation_type_must_match_scheme_reference(session):
    scheme = make_scheme(session, make_admin(session))
    assert_rejected(session, Donation(**donation_kwargs(donation_type="general", donation_scheme_id=scheme.id)))
    assert_rejected(session, Donation(**donation_kwargs(donation_type="scheme")))
    assert_rejected(session, Donation(**donation_kwargs(donation_type="bogus")))
    make_donation(session, donation_type="general")  # no scheme: fine


def test_donation_amount_status_and_uniqueness(session):
    assert_rejected(session, Donation(**donation_kwargs(amount_paise=0)))
    assert_rejected(session, Donation(**donation_kwargs(amount_paise=-100)))
    assert_rejected(session, Donation(**donation_kwargs(status="bogus")))
    make_donation(session, donation_number="DON-1", receipt_number="RC-1")
    assert_rejected(session, Donation(**donation_kwargs(donation_number="DON-1")))
    assert_rejected(session, Donation(**donation_kwargs(receipt_number="RC-1")))


def test_scheme_slug_unique_and_goal_and_dates(session):
    admin = make_admin(session)
    make_scheme(session, admin, slug="food")
    assert_rejected(session, DonationScheme(title="X", slug="food", created_by_admin_id=admin.id))
    assert_rejected(session, DonationScheme(title="X", slug=f"s-{uid()}", goal_amount_paise=0,
                                            created_by_admin_id=admin.id))
    assert_rejected(session, DonationScheme(title="X", slug=f"s-{uid()}", created_by_admin_id=admin.id,
                                            start_date=date(2027, 2, 1), end_date=date(2027, 1, 1)))


# ------------------------- 13. media & gallery -------------------------
def test_media_gallery_relationships_ordering_and_reuse(session):
    admin = make_admin(session)
    m1, m2 = make_media(session, admin), make_media(session, admin)
    a1, a2 = GalleryAlbum(title="One"), GalleryAlbum(title="Two")
    session.add_all([a1, a2])
    session.flush()
    a1.items.append(GalleryItem(media_asset_id=m2.id, display_order=2))
    a1.items.append(GalleryItem(media_asset_id=m1.id, display_order=1))
    a2.items.append(GalleryItem(media_asset_id=m1.id, display_order=1))  # reuse across albums
    session.flush()
    session.expire_all()
    assert [i.media_asset_id for i in a1.items] == [m1.id, m2.id]          # ordered
    assert len(m1.gallery_items) == 2 and admin.media_assets
    assert m1.original_filename == "photo.jpg"                              # metadata preserved


def test_same_asset_cannot_repeat_in_one_album(session):
    admin = make_admin(session)
    media = make_media(session, admin)
    album = GalleryAlbum(title="A")
    session.add(album)
    session.flush()
    session.add(GalleryItem(album_id=album.id, media_asset_id=media.id))
    session.flush()
    assert_rejected(session, GalleryItem(album_id=album.id, media_asset_id=media.id))


def test_media_stored_filename_unique_and_file_type_valid(session):
    admin = make_admin(session)
    make_media(session, admin, stored_filename="dup.jpg")
    assert_rejected(session, MediaAsset(original_filename="a", stored_filename="dup.jpg", file_path="p",
                                        file_type="image", mime_type="image/jpeg", file_size=1,
                                        uploaded_by_admin_id=admin.id))
    assert_rejected(session, MediaAsset(original_filename="a", stored_filename=f"{uid()}.x", file_path="p",
                                        file_type="bogus", mime_type="x", file_size=1,
                                        uploaded_by_admin_id=admin.id))


# ------------------------- 14. foreign key integrity -------------------------
def test_foreign_keys_reject_missing_parents(session):
    admin = make_admin(session)
    ghost = uuid.uuid4()
    assert_rejected(session, CourseRegistration(**registration_kwargs(type("B", (), {"id": ghost}))))
    assert_rejected(session, Batch(course_id=ghost, **batch_kwargs()))
    assert_rejected(session, Story(title="T", slug=f"s-{uid()}", content="x", author_admin_id=ghost))
    assert_rejected(session, GalleryItem(album_id=ghost, media_asset_id=ghost))
    assert_rejected(session, Payment(**payment_kwargs(donation_id=ghost)))
    assert admin.id  # admin itself is untouched


def test_restrict_rules_protect_history(session):
    admin = make_admin(session)
    course = make_course(session, admin)
    batch = make_batch(session, course)
    reg = make_registration(session, batch)
    make_payment(session, registration_id=reg.id)
    media = make_media(session, admin)
    album = GalleryAlbum(title="A")
    session.add(album)
    session.flush()
    session.add(GalleryItem(album_id=album.id, media_asset_id=media.id))
    session.flush()
    assert_rejected(session, delete=reg)      # registration with payments
    assert_rejected(session, delete=batch)    # batch with registrations
    assert_rejected(session, delete=course)   # course with batches
    assert_rejected(session, delete=media)    # media used by an album
    assert_rejected(session, delete=admin)    # admin who created things


def test_deleting_an_album_removes_its_items_but_not_the_media(session):
    admin = make_admin(session)
    media = make_media(session, admin)
    album = GalleryAlbum(title="A")
    album.items.append(GalleryItem(media_asset_id=media.id))
    session.add(album)
    session.flush()
    session.delete(album)
    session.flush()
    assert session.get(MediaAsset, media.id) is not None


# ------------------------- seed -------------------------
def test_seed_is_idempotent_and_creates_no_admin(session):
    first = seed_reference_data(session)
    assert first["permissions"] > 0 and first["roles"] == 4
    second = seed_reference_data(session)
    assert second == {"permissions": 0, "roles": 0, "role_permissions": 0}
    roles = {r.name: r for r in session.scalars(select(Role))}
    assert {"Super Admin", "Content Admin", "Course Admin", "Finance Admin"} <= set(roles)
    assert {p.name for p in roles["Content Admin"].permissions} >= {"articles.create", "profile.update"}
    assert "payments.read" not in {p.name for p in roles["Content Admin"].permissions}
    assert session.scalar(select(Admin).limit(1)) is None
