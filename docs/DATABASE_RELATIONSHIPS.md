# Database Relationships

`→` means "has a foreign key to". ON DELETE behaviour in brackets.

## One-to-one (enforced)
- `guru_profiles`: single row (UNIQUE `is_primary` + CHECK TRUE).
- `guru_profiles.profile_image_id → media_assets` [SET NULL] (optional, at most one image per profile).

## One-to-many
| Parent (one) | Child (many) | FK [on delete] |
|---|---|---|
| admins | admin_activity_logs | `admin_id` [RESTRICT] |
| admins | media_assets | `uploaded_by_admin_id` [RESTRICT] |
| admins | stories | `author_admin_id` [RESTRICT] |
| admins | articles | `author_admin_id` [RESTRICT] |
| admins | courses | `created_by_admin_id` [RESTRICT] |
| admins | donation_schemes | `created_by_admin_id` [RESTRICT] |
| media_assets | stories / articles / courses / donation_schemes / guru_profiles | `featured_image_id` / `course_image_id` / `image_id` / `profile_image_id` [SET NULL] |
| media_assets | gallery_items | `media_asset_id` [RESTRICT] |
| gallery_albums | gallery_items | `album_id` [CASCADE] |
| courses | batches | `course_id` [RESTRICT] |
| batches | course_registrations | `batch_id` [RESTRICT] |
| course_registrations | payments | `registration_id` [RESTRICT] |
| donation_schemes | donations | `donation_scheme_id` [RESTRICT] (NULL for general donations) |
| donations | payments | `donation_id` [RESTRICT] |

A payment references **exactly one** of `registration_id` / `donation_id` (CHECK).

## Many-to-many
| Left | Join table | Right | Notes |
|---|---|---|---|
| admins | `admin_roles` (admin_id, role_id, assigned_at) | roles | admin delete CASCADEs the link; role delete is RESTRICTed while assigned |
| roles | `role_permissions` (role_id, permission_id, created_at) | permissions | both sides CASCADE |
| gallery_albums | `gallery_items` (also carries order, caption) | media_assets | a photo may appear in many albums, once per album |

## Diagram (text)
```
admins ─< admin_roles >─ roles ─< role_permissions >─ permissions
  │ ├──< admin_activity_logs
  │ ├──< media_assets >──< gallery_items >── gallery_albums
  │ ├──< stories, articles        (featured image → media_assets)
  │ ├──< courses ──< batches ──< course_registrations ──< payments >── donations ──┐
  │ └──< donation_schemes ───────────────────────────────< donations (optional)    │
  └ guru_profiles (single row)                                  payments ──────────┘
payment_webhook_events  (standalone log, linked logically by gateway ids)
```

## Deliberately absent
- No `bookings` table (registration + booking are the same row).
- No stored available-seat counter (derived from registrations).
- No visitor accounts (a nullable `visitor_id` can be added by a later migration).
- No password/session/token tables (authentication step).
