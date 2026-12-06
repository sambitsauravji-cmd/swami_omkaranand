# STEP 5: ADMIN DASHBOARD AND OVERVIEW APIs

## Project Context

We are developing a Spiritual Guru Website Platform with two separate frontends:

1. Visitor Website
2. Admin Website

### Approved Technology Stack

- Frontend: HTML5, CSS3, Vanilla JavaScript
- Backend: Python + FastAPI
- Database: PostgreSQL
- ORM: SQLAlchemy 2.x
- Migrations: Alembic
- Validation: Pydantic
- API: REST API using `/api/v1/`

### Previous Steps

- Step 1: Project planning and blueprint.
- Step 2: Backend initialization and database connection.
- Step 3: Database design and implementation.
- Step 4: Admin authentication and role-based access control.

**Your task is to implement Step 5 only: Admin Dashboard Backend APIs.**

---

## 1. Inspect Existing Project

Before coding:

1. Read `PROJECT_BLUEPRINT.md`.
2. Read `DEVELOPMENT_PROGRESS.md`.
3. Read `MODULE_STATUS.md`.
4. Read `docs/DATABASE_DESIGN.md`.
5. Read `docs/ADMIN_AUTHENTICATION.md`.
6. Inspect the existing backend structure.
7. Inspect all database models and relationships.
8. Verify the authentication and permission dependencies from Step 4.

Preserve all existing working functionality.

Do not recreate or unnecessarily restructure the project.

If Step 4 is incomplete or broken, report the issue instead of silently bypassing authentication.

## 2. Create Admin Dashboard API

Create the following endpoint:

`GET /api/v1/admin/dashboard`

This endpoint should return an overview of the website.

Include the following statistics:

### A. Course Statistics

- Total courses.
- Published courses.
- Draft courses.
- Total batches.
- Active/upcoming batches.

### B. Registration Statistics

- Total registrations.
- Pending payments.
- Confirmed registrations.
- Cancelled registrations.
- Expired registrations.

### C. Payment Statistics

- Total successful payments.
- Total failed payments.
- Total pending payments.
- Total successful payment amount.
- Total refunded amount, where supported.

### D. Donation Statistics

- Total donations.
- Successful donations.
- Pending donations.
- Failed donations.
- Total successful donation amount.
- General donations total.
- Scheme-specific donations total.

### E. Content Statistics

- Total stories.
- Published stories.
- Draft stories.
- Total articles.
- Published articles.
- Draft articles.

### F. Administrator Statistics

- Total administrators.
- Active administrators.
- Inactive administrators.

Only show statistics that the logged-in administrator has permission to view.

Do not expose sensitive administrator information.

## 3. Recent Activity

Create dashboard sections for:

### Recent Registrations

Show the latest 5 registrations with:

- Registration number.
- Visitor name.
- Course/batch.
- Registration date.
- Payment status.
- Registration status.

### Recent Donations

Show the latest 5 donations with:

- Donation number.
- Donor name, or Anonymous.
- Donation type.
- Donation amount.
- Donation date.
- Donation status.

### Recent Admin Activities

Show the latest 10 admin activities with:

- Administrator name.
- Action performed.
- Module.
- Description.
- Date and time.

Respect permission checks before displaying each section.

## 4. Revenue and Donation Summary

Create a financial overview.

Include:

- Total successful course payments.
- Total successful donations.
- Total combined successful collections.
- Total refunded amounts, separately identified.
- Monthly collection summary.

Important financial rules:

- Use successful payment records only for collected-payment totals.
- Do not count pending or failed payments as revenue.
- Do not count a payment more than once.
- Avoid adding both a successful payment and its related registration amount.
- Use integer paise for calculations.
- Return formatted currency values only as additional presentation fields.
- Clearly distinguish course collections from donations.
- Clearly distinguish gross successful collections from refunds.

For monthly summaries, return the last 12 calendar months, including months with zero collections.

Use the payment records as the source of truth.

## 5. Dashboard Filters

Support optional query parameters:

- `from_date`
- `to_date`

These filters should apply to date-based dashboard statistics and financial summaries where appropriate.

Requirements:

- Validate date formats.
- Validate that `from_date` is not later than `to_date`.
- Use consistent timezone handling.
- Document which statistics are filtered and which represent current totals.

## 6. API Response Structure

Use a consistent JSON structure.

Example response structure:

{
  "success": true,
  "message": "Dashboard data retrieved successfully",
  "data": {
    "courses": {},
    "registrations": {},
    "payments": {},
    "donations": {},
    "content": {},
    "administrators": {},
    "recent_registrations": [],
    "recent_donations": [],
    "recent_activities": [],
    "financial_summary": {},
    "monthly_collections": []
  }
}

This is an example structure. Adapt it to the existing project's response conventions.

Do not return fabricated statistics or placeholder values.

## 7. Permissions and Security

Use the existing authentication and RBAC system from Step 4.

Create and enforce appropriate dashboard permissions, such as:

- `dashboard.read`
- `registrations.read`
- `payments.read`
- `donations.read`
- `content.read`
- `admins.read`

Requirements:

- Require an authenticated administrator.
- Check permissions before returning protected information.
- Do not allow unauthorized access.
- Do not bypass the existing authentication dependencies.
- Do not expose passwords, hashes, tokens, or other sensitive information.

If new permissions are required, add them through the existing permission seed mechanism.

## 8. Database Query and Performance Requirements

- Use SQLAlchemy queries against existing database models.
- Use database aggregation for counts and financial totals where practical.
- Avoid loading every database record into Python just to calculate totals.
- Avoid N+1 queries.
- Add pagination only if needed for future expandable activity lists.
- Handle empty tables safely.
- Use efficient queries and appropriate existing indexes.
- Do not add unnecessary database tables.

## 9. Backend Structure

Follow the existing project architecture.

Keep responsibilities separated:

- Router: API endpoint and request handling.
- Service: Dashboard business logic and aggregation.
- Schema: Response validation and serialization.
- Authentication dependencies: Admin identity and permissions.

Do not put all dashboard logic directly inside the router.

## 10. Testing

Write Pytest tests for:

1. Dashboard access with valid authentication.
2. Dashboard access without authentication.
3. Dashboard access with insufficient permissions.
4. Correct course counts.
5. Correct registration counts.
6. Correct payment totals.
7. Correct donation totals.
8. Correct monthly collection calculations.
9. Correct date filtering.
10. Empty database handling.
11. Anonymous donor display.
12. Permission-based hiding of dashboard sections.

Use a separate test database.

Never modify or delete development database records during testing.

Run all relevant tests and report actual results.

## 11. Documentation

Create:

`docs/ADMIN_DASHBOARD.md`

Document:

- Dashboard API endpoint.
- Authentication requirements.
- Required permissions.
- Response fields.
- Date filter parameters.
- Financial calculation rules.
- Example API response.
- How to test using Swagger or Postman.

Update:

- `DEVELOPMENT_PROGRESS.md`
- `MODULE_STATUS.md`
- `README.md`

## 12. Strict Development Boundaries

Do not build:

- Admin dashboard frontend UI.
- Visitor frontend.
- Course management APIs.
- Batch management APIs.
- Visitor registration APIs.
- Payment gateway integration.
- Donation processing APIs.
- Email notifications.

These will be handled in later development steps.

Do not introduce new frameworks or paid services.

Do not create fake data to make dashboard statistics look populated.

## 13. Final Completion Report

After implementation, provide:

1. Files created.
2. Files modified.
3. Dashboard APIs implemented.
4. Dashboard statistics available.
5. Permission checks implemented.
6. Financial calculation rules used.
7. Database queries and performance considerations.
8. Tests executed and actual results.
9. Any errors or incomplete features.
10. Confirmation that Steps 2, 3, and 4 still work.

**Important:** Do not claim success without testing. Do not proceed to Step 6 until Step 5 is complete and the completion report is provided.