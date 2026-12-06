# COMMON MASTER PROMPT – SPIRITUAL GURU WEBSITE

## 1. PROJECT OVERVIEW

We are developing a complete website platform for a spiritual Guru (Swamiji).

The platform will consist of two separate websites connected to one centralized Python backend and one shared PostgreSQL database.

### Website 1: Visitor Website

This website is intended for visitors who want to:

- Learn about Swamiji.
- Read his biography, life stories and spiritual teachings.
- Read articles.
- View photographs and gallery collections.
- Access contact information.
- Explore available courses and their schedules.
- Register for courses and batches.
- Make advance payments for courses.
- Make normal donations.
- Donate to specific donation schemes.

### Website 2: Admin Website

This website is intended for authorized administrators who manage the complete platform.

Administrators should be able to:

- Manage Swamiji's profile and information.
- Update biography, introduction and contact details.
- Create, edit, publish and delete stories.
- Create, edit, publish and delete articles.
- Upload and manage photographs.
- Create and manage courses.
- Create fixed course batches with dates, timings and seat capacities.
- View course registrations.
- Manage bookings and payment statuses.
- Create and manage donation schemes.
- View donation records and transaction details.
- Manage administrator accounts and permissions.
- View dashboard statistics and activity logs.

Both websites must use the same backend APIs and database.

---

## 2. FINAL TECHNOLOGY STACK

Use only the following approved technologies unless a change is explicitly discussed and approved.

### Frontend

- HTML5 for website structure.
- CSS3 for styling and responsive layouts.
- Vanilla JavaScript for interactions and API integration.
- Fetch API for communicating with the backend.
- No React, Vue, Angular, Next.js or other frontend frameworks.

The visitor website and admin website must remain separate applications.

### Backend

- Python.
- FastAPI for REST API development.
- SQLAlchemy for database operations.
- PostgreSQL as the primary database.
- Alembic for database migrations.
- Pydantic for request and response validation.
- PyJWT or an appropriate maintained JWT library for authentication.
- Passlib or a suitable maintained password-hashing implementation using Argon2 or bcrypt.
- Pytest for automated backend testing.

### Supporting Tools

- PostgreSQL for persistent data storage.
- pgAdmin for database management.
- Swagger/OpenAPI for API documentation.
- Git and GitHub for version control.
- Postman for API testing.
- Mailpit for local email testing.
- Local filesystem storage for uploaded images during development.
- Razorpay Test Mode for payment integration testing.

Do not introduce paid services or subscriptions during development.

---

## 3. DEVELOPMENT ENVIRONMENT

The project will initially run locally.

Use these example development addresses:

Visitor Website:
http://127.0.0.1:5500

Admin Website:
http://127.0.0.1:5501

Backend:
http://127.0.0.1:8000

Swagger API Documentation:
http://127.0.0.1:8000/docs

PostgreSQL:
localhost:5432

The actual ports may be adjusted if required, but keep the configuration consistent.

All development, testing and database operations should work locally without requiring paid hosting.

---

## 4. SYSTEM ARCHITECTURE

Follow a Modular Monolithic Architecture.

Do not create microservices.

The architecture must contain:

1. Visitor frontend.
2. Admin frontend.
3. Centralized FastAPI backend.
4. PostgreSQL database.
5. Local media storage.
6. External payment integration.

Both frontend applications must communicate with the same backend using REST APIs and JSON responses.

The backend must contain separate modules for individual business functionalities.

Keep business logic separate from API route handlers and database models.

---

## 5. MAIN BACKEND MODULES

Plan the backend around these modules:

1. Authentication and Authorization.
2. Admin Management.
3. Guru Profile Management.
4. Stories Management.
5. Articles Management.
6. Gallery and Media Management.
7. Course Management.
8. Fixed Batch Management.
9. Visitor Registration.
10. Booking Management.
11. Payment Management.
12. Donation Scheme Management.
13. Donation Management.
14. Dashboard and Reports.
15. Admin Activity Logs.
16. Notifications and Email Management.

Every module must have clearly defined responsibilities.

Avoid unnecessary duplication of business logic.

---

## 6. DATABASE REQUIREMENTS

Use PostgreSQL as the single source of truth for application data.

Use SQLAlchemy models and Alembic migrations.

The database must properly represent relationships between entities.

The initial database planning should consider the following entities:

- Admins.
- Roles.
- Permissions.
- Admin-role relationships.
- Role-permission relationships.
- Admin activity logs.
- Guru profiles.
- Stories.
- Articles.
- Gallery.
- Media assets.
- Courses.
- Batches.
- Registrations.
- Bookings.
- Payments.
- Donation schemes.
- Donations.

These are initial planning entities, not an instruction to create every table immediately.

Before implementing the database, analyze the relationships, constraints, indexes, data types and foreign keys.

Important rules:

- Use primary keys and foreign keys correctly.
- Use appropriate unique constraints.
- Store financial amounts as integer paise.
- Maintain created_at and updated_at timestamps where appropriate.
- Use suitable status fields.
- Maintain referential integrity.
- Use database transactions for critical operations.
- Use migrations rather than manually modifying production schemas.

Never use JSON files or in-memory Python variables as permanent storage for registrations, bookings, payments or donations.

JSON can be used for configuration, API communication and optional initial seed data.

---

## 7. AUTHENTICATION AND ADMIN PERMISSIONS

The platform must support multiple administrators.

Implement Role-Based Access Control (RBAC).

Initial role suggestions:

1. Super Admin – Full access.
2. Content Admin – Profile, stories, articles and gallery.
3. Course Admin – Courses, batches and registrations.
4. Finance Admin – Payments and donations.

Roles and permissions should be configurable through the admin management system where appropriate.

Security requirements:

- Password hashing.
- Secure authentication.
- HTTP-only cookies.
- Appropriate cookie security settings.
- Session expiration and logout.
- Authorization middleware/dependencies.
- Login rate limiting.
- Protected admin APIs.
- Proper CORS configuration.
- Admin activity logging.

Never expose passwords, secrets or payment credentials through API responses.

Public APIs must never expose administrator information.

---

## 8. COURSE AND BOOKING REQUIREMENTS

Courses will follow a fixed-batch model.

A course can contain multiple batches.

Each batch must contain:

- Batch name or identifier.
- Course reference.
- Start date.
- End date.
- Start time.
- End time.
- Total seat capacity.
- Available seats or a safely calculated availability.
- Registration deadline, if applicable.
- Course fee or applicable advance amount.
- Batch status.

Visitors must be able to:

1. View published courses.
2. View available batches.
3. Select a batch.
4. Enter registration details.
5. Initiate advance payment.
6. Receive confirmation after successful payment verification.

Booking rules:

- Advance payment is mandatory for paid course bookings.
- A booking must not be confirmed merely because the frontend reports successful payment.
- The backend must verify payment signatures and process trusted payment webhooks.
- Prevent overbooking using database transactions and appropriate locking.
- Temporarily reserve seats during payment.
- Release expired unpaid reservations.
- Prevent duplicate registrations and duplicate payment processing.
- Maintain payment and booking histories.

The exact reservation expiry duration and refund/cancellation policies will be decided during the relevant module development.

---

## 9. DONATION REQUIREMENTS

Support two types of donations:

### Normal Donation

Visitors can choose to make a general donation.

### Scheme-Based Donation

Visitors can select a particular donation scheme or campaign.

Each donation should maintain:

- Donor details.
- Donation amount.
- Donation type.
- Scheme reference, when applicable.
- Payment reference.
- Payment status.
- Transaction timestamp.
- Receipt or confirmation information.

Only verified successful payments should be considered completed donations.

Never trust payment status sent directly by the frontend.

---

## 10. CONTENT MANAGEMENT

The admin website must support dynamic content management.

Content includes:

- Swamiji's profile.
- Biography.
- Stories.
- Articles.
- Contact details.
- Photographs.
- Gallery collections.

The visitor website must fetch this information through public APIs.

Do not hardcode content that administrators are expected to update.

Support content publication statuses such as:

- Draft.
- Published.
- Archived.

Publication scheduling can be introduced as a later requirement.

---

## 11. IMAGE AND FILE MANAGEMENT

During development, use local filesystem storage.

Store uploaded file metadata and paths in PostgreSQL.

Implement:

- File type validation.
- File size validation.
- Unique filenames.
- Secure upload handling.
- Appropriate file access rules.
- Safe deletion and replacement.

Do not store large image binaries directly in PostgreSQL.

Keep the storage implementation modular so that cloud storage can be integrated later without redesigning the entire application.

---

## 12. API DEVELOPMENT STANDARDS

Use REST API conventions.

All APIs must be versioned.

Base path:

/api/v1/

Follow consistent HTTP methods:

- GET – Retrieve information.
- POST – Create resources.
- PUT – Replace resources.
- PATCH – Update resources.
- DELETE – Delete resources.

Maintain separate public and protected admin routes.

Use consistent JSON response structures.

Provide meaningful HTTP status codes.

Validate all incoming data.

Handle errors centrally.

Avoid exposing internal exception traces in production responses.

Document APIs using OpenAPI/Swagger.

Every module should include:

- API routes.
- Request schemas.
- Response schemas.
- Database models where required.
- Service/business logic.
- Authentication requirements.
- Permission requirements.
- Error handling.
- Automated tests.

---

## 13. SECURITY AND DATA INTEGRITY

Security must be considered throughout development, not added at the end.

Implement:

- Password hashing.
- Secure authentication cookies.
- Authorization checks.
- Request validation.
- Rate limiting.
- CORS restrictions.
- Secure file uploads.
- SQL injection prevention through ORM usage and safe query practices.
- Payment signature verification.
- Webhook idempotency.
- Database transactions.
- Proper environment variable handling.
- Logging without exposing sensitive information.

Never commit `.env` files, passwords, API secrets or payment credentials to GitHub.

Create `.env.example` containing only placeholder values.

---

## 14. PROJECT DEVELOPMENT RULES

Follow these rules throughout development:

1. Develop the project module by module.
2. Do not attempt to implement the entire platform in one step.
3. Follow the approved architecture and technology stack.
4. Understand the existing code before modifying it.
5. Do not unnecessarily recreate files or rewrite working modules.
6. Do not introduce unapproved frameworks or paid services.
7. Do not use mock data as a substitute for actual database integration in completed modules.
8. Clearly distinguish temporary test data from real application data.
9. Keep frontend and backend responsibilities separate.
10. Maintain reusable code and consistent naming conventions.
11. Avoid unnecessary dependencies.
12. Write beginner-readable, maintainable code.
13. Explain important implementation decisions.
14. Test each module before proceeding.
15. Never claim that a feature works without actually testing it.
16. Do not remove existing functionality while implementing new features.
17. Maintain API compatibility between the two websites.
18. Use Git commits or checkpoints after completing major modules.

When a new development prompt is provided, implement only the requested module and its necessary dependencies.

Do not independently start unrelated development modules.

If a requirement conflicts with the existing architecture, explain the conflict before making changes.

---

## 15. TESTING REQUIREMENTS

Use Pytest for backend testing.

Test:

- Successful operations.
- Invalid inputs.
- Missing fields.
- Unauthorized access.
- Insufficient permissions.
- Database constraints.
- Duplicate requests.
- Payment success and failure.
- Booking seat capacity.
- Expired reservations.
- Donation records.
- API error responses.

Use a separate test database.

Never run destructive tests against the actual development database without permission.

Test frontend API integration separately.

---

## 16. DOCUMENTATION REQUIREMENTS

Maintain the following documentation:

docs/
    PROJECT_ARCHITECTURE.md
    DATABASE_DESIGN.md
    API_DOCUMENTATION.md
    DEVELOPMENT_PROGRESS.md
    MODULE_STATUS.md

Update the documentation when significant architectural or implementation decisions change.

For each completed module, document:

- What was implemented.
- Files created or modified.
- APIs implemented.
- Database changes.
- Tests performed.
- Test results.
- Known issues.
- Remaining tasks.
- Dependencies on other modules.

Do not mark incomplete or untested functionality as complete.

---

## 17. INITIAL DEVELOPMENT INSTRUCTION

For now, do not build the complete application.

Your first responsibility is to understand and audit the project requirements.

Inspect the existing project directory before making changes.

Then prepare a document named:

PROJECT_BLUEPRINT.md

This document should contain:

1. Project overview.
2. Functional requirements.
3. Non-functional requirements.
4. Final technology stack.
5. System architecture.
6. Frontend and backend responsibilities.
7. Proposed backend module structure.
8. Initial database entity relationships.
9. Proposed API module structure.
10. Authentication and permission strategy.
11. Course booking workflow.
12. Payment verification workflow.
13. Donation workflow.
14. File storage strategy.
15. Security considerations.
16. Development phases and dependencies.
17. Testing strategy.
18. Potential technical risks and solutions.

Also create or update:

DEVELOPMENT_PROGRESS.md

It should track what has been planned, implemented, tested and remains pending.

IMPORTANT:

- Do not start implementing all modules.
- Do not generate unnecessary frontend pages.
- Do not create dummy functionality just to show progress.
- Do not overwrite existing working files.
- Do not assume that a database or backend is already configured.
- If information is missing, document the assumptions instead of inventing requirements.

After preparing the blueprint, provide a clear summary of your findings and wait for the next module-specific development instruction.

---

## FINAL OBJECTIVE

Build a secure, reliable, maintainable and fully database-integrated spiritual Guru platform with two separate websites, one centralized Python backend and one PostgreSQL database.

The finished system must allow visitors to explore Swamiji's information, register for fixed-batch courses, make advance payments and donate, while administrators can manage all content, courses, registrations, payments and donations through a secure dashboard.

Prioritize correctness, data integrity, security and maintainability over unnecessary complexity.