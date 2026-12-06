"""Inspect the REAL PostgreSQL schema (read-only) and compare it with the models.

Run from backend/ after `alembic upgrade head`:  python scripts/verify_schema.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from alembic.autogenerate import compare_metadata  # noqa: E402
from alembic.migration import MigrationContext  # noqa: E402
from sqlalchemy import inspect, text  # noqa: E402

import app.models  # noqa: E402,F401
from app.database.base import Base  # noqa: E402
from app.database.connection import engine  # noqa: E402

EXPECTED = {
    "admins", "roles", "permissions", "admin_roles", "role_permissions", "admin_activity_logs",
    "guru_profiles", "stories", "articles", "media_assets", "gallery_albums", "gallery_items",
    "courses", "batches", "course_registrations", "payments", "payment_webhook_events",
    "donation_schemes", "donations",
}

ok = True
with engine.connect() as conn:
    insp = inspect(conn)
    actual = set(insp.get_table_names()) - {"alembic_version"}
    print(f"Tables in database: {len(actual)} (expected {len(EXPECTED)})")
    if actual != EXPECTED:
        ok = False
        print("  MISSING:", sorted(EXPECTED - actual))
        print("  UNEXPECTED:", sorted(actual - EXPECTED))

    n_fk = n_uq = n_ix = 0
    for t in sorted(actual):
        n_fk += len(insp.get_foreign_keys(t))
        n_uq += len(insp.get_unique_constraints(t))
        n_ix += len(insp.get_indexes(t))
    n_ck = conn.execute(text(
        "SELECT count(*) FROM pg_constraint c JOIN pg_class r ON r.oid=c.conrelid "
        "JOIN pg_namespace n ON n.oid=r.relnamespace WHERE c.contype='c' AND n.nspname='public'"
    )).scalar()
    print(f"Foreign keys: {n_fk} | Unique constraints: {n_uq} | Indexes: {n_ix} | Check constraints: {n_ck}")

    uuid_cols = conn.execute(text(
        "SELECT count(*) FROM information_schema.columns WHERE table_schema='public' "
        "AND column_name='id' AND data_type='uuid'"
    )).scalar()
    print(f"Tables with a native UUID 'id' column: {uuid_cols}")

    money = conn.execute(text(
        "SELECT table_name, column_name, data_type FROM information_schema.columns "
        "WHERE table_schema='public' AND column_name LIKE '%\\_paise' ORDER BY 1,2"
    )).all()
    bad = [m for m in money if m[2] not in ("bigint", "integer")]
    print(f"Money (_paise) columns: {len(money)}; non-integer: {len(bad)}")
    ok &= not bad

    diffs = compare_metadata(MigrationContext.configure(conn, opts={"compare_type": True}), Base.metadata)
    print(f"Differences between models and database: {len(diffs)}")
    for d in diffs:
        print("  ", d)
    ok &= not diffs

    rev = conn.execute(text("SELECT version_num FROM alembic_version")).scalar()
    print("Alembic revision in database:", rev)

print("RESULT:", "SCHEMA OK" if ok else "PROBLEMS FOUND")
sys.exit(0 if ok else 1)
