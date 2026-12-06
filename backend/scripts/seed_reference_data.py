"""Seed roles/permissions into the DEVELOPMENT database (idempotent).

Run from backend/:  python scripts/seed_reference_data.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app.database.connection import SessionLocal  # noqa: E402
from app.database.seed import seed_reference_data  # noqa: E402

with SessionLocal() as session:
    created = seed_reference_data(session)
    session.commit()

print("Seed complete. Newly created:", created)
print("(Running it again should report all zeros.)")
