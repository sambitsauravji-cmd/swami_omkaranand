# STEP 4: ADMIN AUTHENTICATION AND ROLE-BASED ACCESS CONTROL (RBAC)

## Project Context

We are developing a Spiritual Guru Website Platform with two separate frontends:

1. Visitor Website
2. Admin Website

The approved technology stack is:

- Frontend: HTML5, CSS3, Vanilla JavaScript
- Backend: Python with FastAPI
- Database: PostgreSQL
- ORM: SQLAlchemy 2.x
- Migrations: Alembic
- Validation: Pydantic
- API: REST API with `/api/v1/` prefix

The backend and database initialization were completed in Step 2, and the database models and relationships were implemented in Step 3.

**Your task is to implement Step 4 only. Do not start the next development step.**

---

## 1. First Inspect the Existing Project

Before making any changes:

1. Read `PROJECT_BLUEPRINT.md`.
2. Read `DEVELOPMENT_PROGRESS.md`.
3. Read `MODULE_STATUS.md`, if available.
4. Inspect the existing backend folder and database models.
5. Check the existing database schema and Alembic migrations.
6. Understand the existing admin, role, and permission models.

Preserve all working code from previous steps.

Do not recreate the project or replace existing files unnecessarily.

If any required database model or field is missing, document it and create a proper Alembic migration rather than silently changing the database.

## 2. Implement Secure Admin Authentication

Create an admin authentication system using FastAPI.

Implement:

- Admin login using email and password.
- Secure password hashing using Argon2.
- Password verification.
- Admin logout.
- Current logged-in admin information.
- Authentication token/session validation.
- Account active/inactive verification.
- Proper handling of invalid credentials.
- Protection against unauthorized access.

Use secure HTTP-only cookies for authentication where appropriate.

Configure CORS correctly for the separate admin frontend, including credentials.

Do not store authentication tokens in localStorage.

Add appropriate CSRF protection and validate request origins for cookie-authenticated state-changing requests.

Never store plain-text passwords.

## 3. Create Authentication APIs

Implement these endpoints:

| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/api/v1/auth/login` | Admin login |
| POST | `/api/v1/auth/logout` | Admin logout |
| GET | `/api/v1/auth/me` | Get logged-in admin details |
| POST | `/api/v1/auth/change-password` | Change password |

Requirements:

- Validate all incoming data using Pydantic.
- Return consistent JSON responses.
- Use appropriate HTTP status codes.
- Never return password hashes or sensitive authentication information.
- Handle expired or invalid sessions properly.

## 4. Implement Role-Based Access Control (RBAC)

Multiple administrators will use the admin panel.

Each administrator must have roles and permissions.

Use the existing database tables from Step 3:

- `admins`
- `roles`
- `permissions`
- `admin_roles`
- `role_permissions`

Create reusable authentication and authorization dependencies.

Example permissions:

- `dashboard.read`
- `profile.read`
- `profile.update`
- `stories.create`
- `stories.read`
- `stories.update`
- `stories.delete`
- `articles.create`
- `articles.update`
- `gallery.manage`
- `courses.manage`
- `batches.manage`
- `registrations.read`
- `payments.read`
- `donations.manage`
- `admins.manage`
- `roles.manage`

An administrator should only access actions allowed by their assigned permissions.

A super administrator should have full administrative access.

Clearly define how super-admin privileges work and ensure that inactive administrators cannot access protected APIs.

## 5. Admin Management APIs

Create protected APIs for managing administrators.

| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/api/v1/admins` | Create an administrator |
| GET | `/api/v1/admins` | List administrators |
| GET | `/api/v1/admins/{id}` | View administrator |
| PUT | `/api/v1/admins/{id}` | Update administrator |
| PATCH | `/api/v1/admins/{id}/status` | Activate/deactivate administrator |
| PUT | `/api/v1/admins/{id}/roles` | Assign roles |

Requirements:

- Only authorized administrators can manage other administrators.
- Prevent unauthorized role assignment.
- Do not allow accidental removal or deactivation of the last active super administrator.
- Prevent administrators from escalating their own permissions.
- Validate email uniqueness.
- Never expose password hashes.
- Record important administrative actions in `admin_activity_logs`.

Do not implement email invitations or password-reset emails in this step.

## 6. Role and Permission Management APIs

Implement:

| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/api/v1/roles` | Create role |
| GET | `/api/v1/roles` | List roles |
| PUT | `/api/v1/roles/{id}` | Update role |
| DELETE | `/api/v1/roles/{id}` | Delete role |
| GET | `/api/v1/permissions` | List available permissions |
| PUT | `/api/v1/roles/{id}/permissions` | Assign permissions to a role |

Requirements:

- Only authorized administrators can manage roles and permissions.
- Prevent deletion of roles that are protected or still required.
- Validate permission names against the available permission records.
- Avoid duplicate roles and permissions.

## 7. Initial Super Administrator Setup

Create a safe one-time command or script to create the first super administrator.

Requirements:

- Ask for the administrator's name, email, and password securely.
- Hash the password before storing it.
- Never hardcode default credentials.
- Never print the password in logs.
- Prevent accidental creation of multiple initial super administrators.
- Make the command safe to run again.

Seed the initial roles and permissions using an idempotent seed script.

Do not create fake administrator accounts.

## 8. Security Requirements

Implement:

- Argon2 password hashing.
- Secure cookie settings appropriate to the development environment.
- Authentication and permission checks on protected routes.
- Input validation.
- Protection against privilege escalation.
- Login error handling that does not reveal whether an email exists.
- Basic login attempt protection.
- Safe session expiration and logout.
- No sensitive data in application logs.
- No hardcoded secrets in source code.

Keep development configuration separate from production configuration.

## 9. Testing

Write Pytest tests for:

1. Successful admin login.
2. Login with an incorrect password.
3. Login with an unknown email.
4. Login by an inactive administrator.
5. Successful logout.
6. Accessing protected routes without authentication.
7. Accessing routes with insufficient permissions.
8. Accessing routes with correct permissions.
9. Super administrator access.
10. Creating and updating administrators.
11. Role assignment and permission validation.
12. Preventing deactivation of the last active super administrator.

Use a separate test database.

Never run tests that modify the actual development database.

Run the tests and report the real results.

## 10. API Documentation

Update FastAPI Swagger documentation.

Make sure the authentication endpoints and protected APIs are properly documented.

Explain how to authenticate and test protected endpoints using Swagger or Postman.

## 11. Update Project Documentation

Update:

- `DEVELOPMENT_PROGRESS.md`
- `MODULE_STATUS.md`
- `README.md`

Create:

`docs/ADMIN_AUTHENTICATION.md`

Document:

- How admin authentication works.
- How to create the first super administrator.
- How roles and permissions work.
- How to create additional administrators.
- How to test protected APIs.
- Important security settings.

## 12. Strict Development Boundaries

Do not implement:

- Visitor registration/login.
- Course management APIs.
- Batch management APIs.
- Payment gateway integration.
- Donation processing.
- Email notifications.
- Admin frontend UI.
- Visitor frontend UI.

These will be handled in later steps.

Do not introduce React, Vue, Angular, Node.js, MongoDB, Supabase, or paid services.

Keep the implementation compatible with the existing Python FastAPI and PostgreSQL architecture.

---

## 13. Final Completion Report

After completing the work, provide a report containing:

1. Files created.
2. Files modified.
3. Authentication features implemented.
4. APIs created.
5. Roles and permissions implemented.
6. Super administrator setup instructions.
7. Database migrations created and applied, if any.
8. Security measures implemented.
9. Tests executed and their actual results.
10. Any errors or incomplete work.
11. Confirmation that previous Step 2 and Step 3 functionality still works.

**Important:** Do not claim that something works unless you have actually tested it. Do not proceed to Step 5 until this step is complete and the completion report is provided.