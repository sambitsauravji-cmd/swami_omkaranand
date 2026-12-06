# STEP 3: COMPLETE DATABASE DESIGN AND IMPLEMENTATION

## 1. OBJECTIVE

Implement the complete PostgreSQL database architecture for the Spiritual Guru Website Platform.

Step 2 has already been completed.

The existing backend uses:

- Python
- FastAPI
- PostgreSQL
- SQLAlchemy 2.x
- Alembic
- Pydantic

Now we need to design and implement the actual database structure.

Follow these existing project documents:

- PROJECT_BLUEPRINT.md
- DEVELOPMENT_PROGRESS.md
- MODULE_STATUS.md
- README.md

First inspect the existing backend implementation and database connection.

Do not recreate or overwrite working configurations.

IMPORTANT: This step focuses on database design, SQLAlchemy models, relationships, constraints, indexes and migrations.

Do not implement API endpoints, authentication workflows, frontend pages, payment processing or business logic yet.

---

## 2. DATABASE DESIGN PRINCIPLES

Follow these principles:

1. Use PostgreSQL as the primary database.
2. Use SQLAlchemy 2.x declarative models.
3. Use UUID primary keys for application entities.
4. Use foreign keys for relationships.
5. Maintain referential integrity.
6. Use appropriate unique constraints.
7. Add indexes to frequently queried columns.
8. Use appropriate data types.
9. Use timestamps for tracking records.
10. Use database transactions for critical operations.
11. Avoid unnecessary duplication.
12. Follow database normalization principles.
13. Use integer paise for financial amounts.
14. Use appropriate database-level constraints.
15. Use Alembic for every schema modification.

Use UTC for stored timestamps and keep the application timezone configurable, with Asia/Kolkata as the initial display timezone.

Do not use floating-point types for financial values.

---

## 3. DATABASE MODULES

Design the database around the following modules.

### MODULE A: ADMIN MANAGEMENT

Create the following tables:

1. admins
2. roles
3. permissions
4. admin_roles
5. role_permissions
6. admin_activity_logs

#### admins

Suggested fields:

- id
- full_name
- email
- password_hash
- is_active
- is_super_admin
- last_login_at
- created_at
- updated_at

Requirements:

- Email must be unique.
- Password must never be stored in plain text.
- Inactive administrators must be distinguishable from active ones.
- Avoid storing unnecessary authentication information here.

#### roles

Suggested fields:

- id
- name
- description
- created_at
- updated_at

Initial roles:

- Super Admin
- Content Admin
- Course Admin
- Finance Admin

#### permissions

Suggested fields:

- id
- name
- description
- module
- action

Examples:

- profile.read
- profile.update
- articles.create
- articles.update
- courses.create
- registrations.read
- donations.read
- payments.read
- admins.manage

#### admin_roles

Connect administrators with their assigned roles.

Support multiple roles per administrator.

#### role_permissions

Connect roles with permissions.

#### admin_activity_logs

Suggested fields:

- id
- admin_id
- action
- module
- entity_type
- entity_id
- description
- ip_address
- created_at

Activity logs should preserve the identity of the administrator responsible for an action.

Do not store passwords, payment secrets or sensitive credentials in logs.

---

### MODULE B: GURU PROFILE

Create:

guru_profiles

Suggested fields:

- id
- full_name
- display_name
- short_bio
- biography
- introduction
- profile_image_id
- contact_email
- contact_phone
- address
- website_url
- created_at
- updated_at

Requirements:

- Support one primary Guru profile initially.
- Enforce the single-profile requirement through an appropriate database constraint.
- Allow the profile to be updated without creating duplicate profiles.
- Keep profile images connected to the media system.

Do not assume the actual profile information. These fields will be populated by the administrator.

---

### MODULE C: STORIES AND ARTICLES

Create:

1. stories
2. articles

Both tables should support content management.

Suggested common fields:

- id
- title
- slug
- short_description
- content
- featured_image_id
- status
- author_admin_id
- published_at
- created_at
- updated_at

Additional fields can be introduced when necessary.

Content status should support:

- draft
- published
- archived

Requirements:

- Slugs must be unique within their respective content tables.
- Draft content must not be treated as publicly published content.
- Track which administrator created the content.
- Track publication timestamps.
- Support optional featured images.
- Allow future publication scheduling through a nullable scheduled publication timestamp if needed, without implementing a scheduler now.

Do not duplicate the same content-management functionality unnecessarily.

---

### MODULE D: GALLERY AND MEDIA

Create:

1. media_assets
2. gallery_albums
3. gallery_items

#### media_assets

Suggested fields:

- id
- original_filename
- stored_filename
- file_path
- file_type
- mime_type
- file_size
- alt_text
- uploaded_by_admin_id
- created_at

#### gallery_albums

Suggested fields:

- id
- title
- description
- status
- created_at
- updated_at

#### gallery_items

Suggested fields:

- id
- album_id
- media_asset_id
- display_order
- caption
- created_at

Requirements:

- A media asset can be reused where appropriate.
- Gallery items must reference existing media assets.
- Preserve the original filename as metadata.
- Store file paths instead of image binaries.
- Support ordering photographs within albums.
- Avoid duplicate gallery records for the same asset in the same album.

---

### MODULE E: COURSES AND FIXED BATCHES

Create:

1. courses
2. batches

#### courses

Suggested fields:

- id
- title
- slug
- short_description
- description
- course_image_id
- default_fee_paise
- currency
- duration_description
- status
- created_by_admin_id
- created_at
- updated_at

#### batches

Suggested fields:

- id
- course_id
- batch_name
- start_date
- end_date
- start_time
- end_time
- timezone
- total_seats
- fee_override_paise
- registration_deadline
- status
- created_at
- updated_at

Requirements:

- One course can contain multiple batches.
- Each batch belongs to exactly one course.
- Seat capacity must be a positive integer.
- End date must not precede start date.
- End time must be valid relative to the schedule.
- Batch status should support draft, published, completed and cancelled.
- Course and batch publication status must be distinguishable.
- A batch can optionally override the course's default fee.
- Store timezone information explicitly.
- Do not store an independently editable available-seat count that can become inconsistent with registrations.

Available seats should be calculated from capacity and valid active reservations or confirmed registrations.

---

### MODULE F: COURSE REGISTRATIONS AND BOOKINGS

Create:

course_registrations

This table will represent the visitor's registration and booking for a fixed course batch.

Do not create an unnecessary separate bookings table if it would duplicate the same information.

Suggested fields:

- id
- registration_number
- batch_id
- full_name
- email
- phone
- additional_details
- amount_due_paise
- currency
- status
- reservation_expires_at
- confirmed_at
- cancelled_at
- created_at
- updated_at

Registration status should support:

- pending_payment
- confirmed
- expired
- cancelled

Requirements:

- Each registration belongs to one batch.
- Store visitor details with the registration.
- Do not require visitor accounts in the initial database design.
- Keep the schema compatible with optional visitor accounts in the future.
- Snapshot the applicable course fee at registration time.
- Store reservation expiry information.
- Confirmed registrations must be distinguishable from pending registrations.
- Prevent duplicate registration numbers.
- Design constraints to prevent duplicate active registrations for the same visitor and batch where appropriate.

IMPORTANT:

Seat reservations and capacity management will be implemented in a later booking module.

For now, design the schema to support safe concurrent seat reservations using PostgreSQL transactions and appropriate locking.

Do not introduce a separate seat counter that can become inconsistent with actual registrations.

---

### MODULE G: PAYMENTS

Create:

payments
payment_webhook_events

#### payments

Suggested fields:

- id
- registration_id
- donation_id
- gateway
- gateway_order_id
- gateway_payment_id
- gateway_signature_verified
- amount_paise
- currency
- status
- payment_method
- paid_at
- created_at
- updated_at

Payment status should support:

- created
- pending
- successful
- failed
- refunded
- partially_refunded

IMPORTANT DATABASE RULE:

A payment must belong to exactly one payment target:

- A course registration, OR
- A donation.

Never allow one payment record to belong to both simultaneously or neither.

Use appropriate foreign keys and a database CHECK constraint.

Allow multiple payment attempts for one registration or donation.

Store payment amounts as integer paise.

Gateway identifiers must have appropriate uniqueness constraints where applicable.

#### payment_webhook_events

Suggested fields:

- id
- gateway
- gateway_event_id
- event_type
- payload
- processing_status
- processed_at
- created_at

Requirements:

- Store webhook event identifiers.
- Prevent duplicate processing using unique constraints.
- Preserve sufficient event metadata for debugging and reconciliation.
- Do not expose sensitive payment data.

---

### MODULE H: DONATIONS

Create:

1. donation_schemes
2. donations

#### donation_schemes

Suggested fields:

- id
- title
- slug
- description
- image_id
- goal_amount_paise
- currency
- start_date
- end_date
- status
- created_by_admin_id
- created_at
- updated_at

#### donations

Suggested fields:

- id
- donation_number
- donor_name
- donor_email
- donor_phone
- donation_type
- donation_scheme_id
- amount_paise
- currency
- status
- anonymous
- receipt_number
- created_at
- updated_at

Donation type should support:

- general
- scheme

Requirements:

- A donation can be a general donation without a scheme.
- A scheme-based donation must reference an existing donation scheme.
- Enforce this relationship with appropriate database constraints.
- Support multiple donations for one scheme.
- Preserve donor information and transaction history.
- Donation status must distinguish pending, successful, failed and refunded donations.
- Store receipt information where available.
- Do not assume tax exemption eligibility or issue tax-related claims automatically.

---

## 4. IMPORTANT DATABASE RELATIONSHIPS

Implement and verify these relationships:

- One administrator can have multiple roles.
- One role can have multiple permissions.
- One administrator can create multiple articles.
- One administrator can create multiple stories.
- One course can have multiple batches.
- One batch can have multiple registrations.
- One registration can have multiple payment attempts.
- One donation scheme can have multiple donations.
- One donation can have multiple payment attempts.
- One media asset can be referenced by different content entities.
- One gallery album can contain multiple gallery items.
- One administrator can upload multiple media assets.
- One administrator can have multiple activity logs.

Use SQLAlchemy relationship definitions correctly.

Avoid circular imports and poorly structured model dependencies.

---

## 5. DATABASE CONSTRAINTS AND INDEXES

Carefully implement:

### Unique constraints

- Admin email.
- Role name.
- Permission name.
- Article slug.
- Story slug.
- Course slug.
- Donation scheme slug.
- Registration number.
- Donation number.
- Gateway event ID within the relevant gateway.
- Gateway payment/order identifiers where appropriate.

### Check constraints

- Financial amounts cannot be negative.
- Seat capacity must be positive.
- Start and end dates must be valid.
- Registration payment target must be exactly one of registration or donation.
- Donation type must match the presence or absence of a scheme reference.
- Content status must contain an allowed value.
- Payment status must contain an allowed value.

### Indexes

Add indexes for frequently searched fields:

- Email.
- Foreign keys.
- Slugs.
- Registration status.
- Batch status.
- Course status.
- Donation scheme status.
- Payment status.
- Created timestamps.
- Publication timestamps.

Do not add indexes blindly. Explain important index choices.

---

## 6. SQLALCHEMY IMPLEMENTATION

Implement the database models in a modular structure.

Suggested structure:

backend/
    app/
        models/
            __init__.py
            admin.py
            role.py
            permission.py
            activity_log.py
            guru_profile.py
            story.py
            article.py
            media.py
            gallery.py
            course.py
            batch.py
            registration.py
            payment.py
            payment_webhook.py
            donation_scheme.py
            donation.py

Adjust the filenames if required for clean organization.

Requirements:

- Use SQLAlchemy 2.x typed mappings.
- Use Mapped and mapped_column where appropriate.
- Define relationships explicitly.
- Define foreign key behavior.
- Use suitable cascade rules.
- Avoid accidental deletion of financial records.
- Use server-side defaults where appropriate.
- Keep model definitions readable.
- Import all models correctly into the shared Base metadata.

For important financial and historical records, prefer controlled status changes or soft deletion over destructive deletion.

---

## 7. PYDANTIC SCHEMAS

Create basic Pydantic schemas for database-related data validation where useful.

Separate schemas into:

- Create schemas.
- Update schemas.
- Read/response schemas.

Do not expose password hashes or sensitive internal fields.

Do not create API routes in this step.

The objective is to prepare reusable validation structures for future API modules.

---

## 8. ALEMBIC MIGRATIONS

Configure Alembic to detect all registered SQLAlchemy models.

Generate the initial migration.

Review the generated migration before applying it.

Requirements:

1. Verify all expected tables are included.
2. Verify foreign keys.
3. Verify indexes.
4. Verify unique constraints.
5. Verify check constraints.
6. Verify default values.
7. Verify database column types.
8. Apply the migration to the development database.
9. Verify the resulting PostgreSQL schema.

Never modify the database manually as a replacement for migrations.

Do not delete or recreate the database simply to make a migration work.

If the migration fails, inspect and fix the actual cause.

---

## 9. DATABASE VERIFICATION

After applying migrations, verify:

- All expected tables exist.
- All foreign keys are correct.
- All relationships work.
- All important constraints are present.
- All indexes are created.
- UUID generation works.
- Timestamp fields work.
- Integer paise fields work.
- SQLAlchemy can query the models.
- Alembic reports no pending migrations.

Use PostgreSQL inspection queries or pgAdmin to verify the actual schema.

Do not rely only on the generated Python model definitions.

---

## 10. SEED DATA

Prepare an optional database seed script for initial non-sensitive reference data.

It may create:

- Initial administrator roles.
- Initial permissions.
- Role-permission mappings.

Do not create a default administrator with a hardcoded password.

Do not insert invented Guru profile information, articles, stories, courses or donations.

Make the seed operation safe to run more than once without creating duplicate records.

---

## 11. TESTING

Write Pytest tests for database models and constraints.

Test:

1. Administrator creation.
2. Unique administrator email.
3. Role-permission relationships.
4. Guru profile uniqueness.
5. Article and story slug uniqueness.
6. Course-to-batch relationships.
7. Batch seat capacity validation.
8. Registration-to-batch relationships.
9. Multiple payment attempts for one registration.
10. Payment target CHECK constraint.
11. Donation scheme relationships.
12. Donation type consistency.
13. Media and gallery relationships.
14. Foreign key integrity.
15. Database migration success.

Use a separate test database.

Never run destructive tests against the main development database.

---

## 12. DOCUMENTATION

Create or update:

docs/DATABASE_DESIGN.md
docs/DATABASE_RELATIONSHIPS.md

The documentation must include:

- All database tables.
- Their purposes.
- Column names and data types.
- Primary keys.
- Foreign keys.
- Unique constraints.
- Check constraints.
- Indexes.
- One-to-one relationships.
- One-to-many relationships.
- Many-to-many relationships.
- Important design decisions.

Also update:

PROJECT_BLUEPRINT.md
DEVELOPMENT_PROGRESS.md
MODULE_STATUS.md
README.md

Include the migration revision and verification results.

---

## 13. IMPORTANT RESTRICTIONS

Do not implement:

- Admin login.
- JWT authentication.
- Admin management APIs.
- Article APIs.
- Story APIs.
- Gallery APIs.
- Course APIs.
- Booking APIs.
- Razorpay integration.
- Donation APIs.
- Email sending.
- Frontend development.

These will be developed in their respective later steps.

Do not introduce unnecessary tables or complex architecture.

If an important design decision is ambiguous, document the assumption and explain it rather than silently inventing requirements.

Preserve the existing Step 2 implementation.

---

## 14. FINAL COMPLETION REPORT

After implementation, provide:

1. Complete list of database tables created.
2. Database relationship summary.
3. SQLAlchemy model files created.
4. Pydantic schemas created.
5. Constraints implemented.
6. Indexes implemented.
7. Alembic migration revision.
8. Migration execution result.
9. Database verification results.
10. Test results.
11. Any design assumptions.
12. Remaining issues.
13. Exact commands to inspect and manage migrations.

Update DEVELOPMENT_PROGRESS.md accurately.

Do not claim success without executing the migrations and verifying the actual PostgreSQL schema.

After completing this step, stop and wait for the next module-specific instruction.

# FINAL OBJECTIVE

Create a complete, normalized, secure and scalable PostgreSQL database foundation for the Spiritual Guru Website Platform.

The database must support the future visitor website, admin website, multiple administrators, dynamic content, fixed course batches, course registrations, advance payments, general donations and scheme-based donations.

Prioritize data integrity, maintainability and correctness over unnecessary complexity.