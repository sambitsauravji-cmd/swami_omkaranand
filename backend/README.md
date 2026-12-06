# Spiritual Guru Platform – Backend

FastAPI + PostgreSQL + SQLAlchemy 2.x + Alembic. Step 2: initialization and
database connection only (no business modules yet).

## Requirements
- Python 3.11+ (developed against 3.12)
- PostgreSQL 14+ running locally on port 5432

## Setup (macOS/Linux)
```bash
cd backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```
Edit `.env` and replace `username:password` with your real local PostgreSQL
credentials (URL-encode special characters). `.env` is git-ignored.

## PostgreSQL
```bash
# macOS (Homebrew)            # Ubuntu/Debian
brew install postgresql@16    sudo apt install postgresql
brew services start postgresql@16   sudo systemctl start postgresql

psql -U postgres -c "CREATE DATABASE spiritual_guru_db;"
psql -U postgres -c "CREATE DATABASE spiritual_guru_test_db;"
```
Use your own role instead of `postgres` if you created one (macOS Homebrew uses
your OS username and no password by default).

## Verify the connection (real query)
```bash
python scripts/check_db_connection.py
```

## Run
```bash
uvicorn app.main:app --reload
```
- API root: http://127.0.0.1:8000/
- Swagger: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc
- Health: http://127.0.0.1:8000/api/v1/health
- DB health: http://127.0.0.1:8000/api/v1/health/database

## Tests
```bash
pytest -v
```
Tests that need PostgreSQL use `TEST_DATABASE_URL` only (name must contain
"test"); they are skipped if it is not set. The development DB is never used.

## Migrations (Alembic)
```bash
alembic current                          # connects & reads migration state
alembic revision --autogenerate -m "msg" # once models exist
alembic upgrade head
```

## Structure notes
Matches the Step 2 specification. Additions (documented): `alembic.ini`,
`pytest.ini`, `scripts/check_db_connection.py`, `app/schemas/health.py`,
`app/routers/health.py`, `app/services/health_service.py` (keeps logic out of routes).

## Database (Step 3)
19 tables; see `docs/DATABASE_DESIGN.md` and `docs/DATABASE_RELATIONSHIPS.md`.
```bash
alembic revision --autogenerate -m "initial schema"   # first time only; review the generated file
alembic upgrade head
alembic check                                          # models and database agree
python scripts/verify_schema.py                        # inspect the real schema
python scripts/seed_reference_data.py                  # roles + permissions (idempotent, no admin created)
pytest -v                                              # model/constraint tests (TEST database, rebuilt by migrations)
```
WARNING: the model tests **drop and rebuild the schema of `TEST_DATABASE_URL`** (never the dev DB).
