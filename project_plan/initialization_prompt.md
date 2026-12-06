# STEP 2: BACKEND PROJECT INITIALIZATION AND DATABASE CONNECTION

## 1. OBJECTIVE

Initialize the backend foundation for the Spiritual Guru Website Platform.

Follow the previously established COMMON MASTER PROMPT and PROJECT_BLUEPRINT.md.

The project uses:

- Python
- FastAPI
- PostgreSQL
- SQLAlchemy
- Alembic
- Pydantic
- Uvicorn
- Pytest

The backend must be properly structured, configurable, maintainable and ready for future module development.

IMPORTANT: This step is strictly for backend initialization and database integration. Do not implement application business modules yet.

---

## 2. FIRST INSPECT THE EXISTING PROJECT

Before making changes:

1. Inspect the complete existing project structure.
2. Read PROJECT_BLUEPRINT.md.
3. Read DEVELOPMENT_PROGRESS.md.
4. Check whether a backend directory already exists.
5. Check whether Python virtual environment is configured.
6. Check whether PostgreSQL is installed and available.
7. Identify existing dependencies and configurations.

Do not overwrite working files unnecessarily.

If the project already contains some of these configurations, reuse and improve them instead of creating duplicates.

---

## 3. CREATE THE BACKEND STRUCTURE

Create the following structure:

backend/
│
├── app/
│   ├── __init__.py
│   │
│   ├── main.py
│   │
│   ├── config/
│   │   ├── __init__.py
│   │   └── settings.py
│   │
│   ├── database/
│   │   ├── __init__.py
│   │   ├── connection.py
│   │   └── base.py
│   │
│   ├── models/
│   │   └── __init__.py
│   │
│   ├── schemas/
│   │   └── __init__.py
│   │
│   ├── routers/
│   │   └── __init__.py
│   │
│   ├── services/
│   │   └── __init__.py
│   │
│   ├── middleware/
│   │   └── __init__.py
│   │
│   └── utils/
│       └── __init__.py
│
├── tests/
│   └── __init__.py
│
├── uploads/
│
├── alembic/
│
├── requirements.txt
│
├── .env
│
├── .env.example
│
├── .gitignore
│
└── README.md

Adjust the structure only when technically necessary and document the reason.

---

## 4. PYTHON ENVIRONMENT

Configure a Python virtual environment.

Use:

python3 -m venv venv

Activate it on macOS/Linux:

source venv/bin/activate

Install the required dependencies.

Initial dependencies should include:

- fastapi
- uvicorn[standard]
- sqlalchemy
- psycopg
- alembic
- pydantic
- pydantic-settings
- python-dotenv
- pytest
- httpx

Use compatible, stable versions and pin dependencies appropriately.

Do not install unnecessary packages.

Create requirements.txt.

---

## 5. ENVIRONMENT CONFIGURATION

Configure environment variables using .env.

Create the following initial configuration:

APP_NAME=Spiritual Guru Platform
APP_ENV=development
DEBUG=true

DATABASE_URL=postgresql+psycopg://username:password@localhost:5432/spiritual_guru_db

API_V1_PREFIX=/api/v1

CORS_ORIGINS=http://127.0.0.1:5500,http://127.0.0.1:5501

The database username and password must be replaced with actual local PostgreSQL credentials.

Create .env.example with placeholder values only.

Never commit .env to Git.

Use Pydantic Settings to load and validate configuration.

Do not hardcode database credentials in Python files.

---

## 6. POSTGRESQL DATABASE SETUP

Configure PostgreSQL as the primary database.

Database name:

spiritual_guru_db

Instructions:

1. Check whether PostgreSQL is installed.
2. Check whether the PostgreSQL service is running.
3. Verify that the required database exists.
4. If it does not exist, provide the exact command to create it.
5. Configure SQLAlchemy to connect to the database.
6. Verify the connection using an actual database query.

Do not assume PostgreSQL is installed or that the database already exists.

If local PostgreSQL setup requires user intervention, explain the commands clearly.

Do not print passwords in terminal output or documentation.

---

## 7. SQLALCHEMY CONFIGURATION

Configure SQLAlchemy 2.x.

Implement:

- Database engine.
- SessionLocal or equivalent session factory.
- Declarative Base.
- Database session dependency.
- Connection lifecycle management.

Use the modern SQLAlchemy 2.x approach.

Create reusable database dependencies that future FastAPI routers can use.

Ensure database sessions are properly closed after requests.

Do not create all application database models in this step.

---

## 8. FASTAPI APPLICATION INITIALIZATION

Configure app/main.py.

Implement:

1. FastAPI application instance.
2. Application title and description.
3. API version information.
4. CORS middleware.
5. Health-check endpoint.
6. Database connectivity endpoint.
7. Centralized basic error handling.
8. Startup and shutdown handling where appropriate.

Create these initial endpoints:

GET /

Expected response:

{
  "message": "Spiritual Guru Platform API",
  "status": "running"
}

GET /api/v1/health

Expected response:

{
  "status": "healthy"
}

GET /api/v1/health/database

This endpoint must perform an actual database connectivity check.

If the database is available:

{
  "status": "connected",
  "database": "postgresql"
}

If the database is unavailable, return an appropriate error status without exposing internal credentials or exception details.

Do not report the database as connected merely because the application starts successfully.

---

## 9. API DOCUMENTATION

Enable FastAPI Swagger documentation.

Swagger URL:

http://127.0.0.1:8000/docs

ReDoc URL:

http://127.0.0.1:8000/redoc

Configure meaningful API descriptions and tags.

Keep the API version prefix consistent.

---

## 10. ALEMBIC CONFIGURATION

Initialize Alembic for database migrations.

Configure it to use the SQLAlchemy database configuration.

Requirements:

- Import the correct declarative Base metadata.
- Load the database URL from environment settings.
- Support future automatic migration generation.
- Avoid committing database passwords into migration configuration.
- Verify that Alembic can inspect the database metadata.

Do not generate unnecessary business tables yet.

---

## 11. GIT AND SECURITY CONFIGURATION

Create or update .gitignore.

It must exclude:

- venv/
- .env
- __pycache__/
- *.pyc
- .pytest_cache/
- .coverage
- Temporary files.
- Unnecessary local uploads.
- Local development database artifacts.

Keep .env.example in Git.

Never commit credentials or sensitive configuration.

---

## 12. INITIAL TESTING

Create basic Pytest tests.

Test:

1. Root API endpoint.
2. Health endpoint.
3. Application initialization.
4. Database connectivity endpoint when a test database is available.

Use a separate test database configuration.

Do not allow tests to accidentally modify the development database.

Test the application through actual HTTP requests using FastAPI's TestClient or HTTPX.

---

## 13. RUNNING THE APPLICATION

The backend should run using:

uvicorn app.main:app --reload

Expected development address:

http://127.0.0.1:8000

Verify:

- Application starts without errors.
- Root endpoint works.
- Health endpoint works.
- Swagger documentation opens.
- PostgreSQL connection succeeds.
- Alembic is configured correctly.
- Tests pass.

---

## 14. DOCUMENTATION UPDATES

Update the following files:

README.md
DEVELOPMENT_PROGRESS.md
MODULE_STATUS.md

Document:

- Backend setup.
- Python version.
- Dependencies.
- Virtual environment setup.
- PostgreSQL installation/configuration requirements.
- Database creation commands.
- Environment variable configuration.
- How to run the backend.
- API documentation URL.
- Database connection verification.
- Test commands.
- Known issues.

Update PROJECT_BLUEPRINT.md only if a genuine architectural decision changes.

---

## 15. IMPORTANT EXECUTION RULES

- Do not develop authentication yet.
- Do not create admin accounts yet.
- Do not create course or booking models yet.
- Do not integrate Razorpay yet.
- Do not implement donation functionality yet.
- Do not develop frontend pages.
- Do not introduce Docker unless separately approved.
- Do not use a cloud database.
- Do not replace PostgreSQL with SQLite.
- Do not use mock database connections.
- Do not claim successful database integration without testing it.

Work step by step.

If a required installation or configuration requires my permission or credentials, stop and explain the exact action needed.

---

## 16. FINAL COMPLETION REPORT

After implementation, provide a report containing:

1. Files created.
2. Files modified.
3. Python environment status.
4. Installed dependencies.
5. PostgreSQL installation and service status.
6. Database connection test result.
7. FastAPI startup result.
8. API endpoint test results.
9. Swagger documentation status.
10. Alembic configuration status.
11. Pytest results.
12. Remaining issues.
13. Exact commands to start the backend in future sessions.

Update DEVELOPMENT_PROGRESS.md with accurate results.

Do not mark this step complete until the backend and database connectivity have actually been verified.

After finishing, stop and wait for the next module-specific development instruction.