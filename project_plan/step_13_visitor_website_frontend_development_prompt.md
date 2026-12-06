# STEP 13: VISITOR WEBSITE FRONTEND DEVELOPMENT

## 1. Project Context

We are developing a Spiritual Guru Website Platform with two separate websites:

1. Visitor Website
2. Admin Website

The Admin Website and backend APIs are developed in previous steps.

Now build the public-facing visitor website.

### Approved Technology Stack

- HTML5
- CSS3
- Vanilla JavaScript
- Python FastAPI backend
- PostgreSQL database
- REST API integration

STRICTLY DO NOT USE:

- React
- Vue
- Angular
- Next.js
- TypeScript
- Tailwind CSS
- Bootstrap
- Node.js frontend frameworks

Use plain HTML, CSS and JavaScript.

## 2. First Inspect the Existing Project

Before coding:

1. Read `PROJECT_BLUEPRINT.md`.
2. Read `DEVELOPMENT_PROGRESS.md`.
3. Read `MODULE_STATUS.md`.
4. Read all relevant public API documentation.
5. Inspect the existing backend endpoints.
6. Inspect the admin frontend design and branding.
7. Inspect course registration and payment workflows.
8. Inspect donation and gallery APIs.

Preserve all previous working functionality.

Do not invent API endpoints or fake content.

Use actual backend APIs wherever available.

## 3. Visitor Website Structure

Create a separate visitor frontend directory.

Suggested structure:

visitor/
├── index.html
├── about.html
├── stories.html
├── story-details.html
├── articles.html
├── article-details.html
├── gallery.html
├── courses.html
├── course-details.html
├── registration.html
├── payment.html
├── payment-success.html
├── payment-failed.html
├── donations.html
├── donation-details.html
├── donation-payment.html
├── donation-receipt.html
├── contact.html
├── css/
│   ├── style.css
│   ├── home.css
│   ├── pages.css
│   ├── components.css
│   └── responsive.css
├── js/
│   ├── config.js
│   ├── api.js
│   ├── navigation.js
│   ├── home.js
│   ├── profile.js
│   ├── stories.js
│   ├── articles.js
│   ├── gallery.js
│   ├── courses.js
│   ├── registration.js
│   ├── payment.js
│   ├── donations.js
│   └── contact.js
└── assets/
    ├── images/
    ├── icons/
    └── fonts/

You may improve the structure if necessary, but keep the website modular.

Do not place all functionality inside one JavaScript file.

## 4. Website Design Direction

Create a beautiful, elegant and trustworthy spiritual website.

Design goals:

- Calm and peaceful visual experience.
- Indian spiritual aesthetic.
- Warm neutral backgrounds.
- Elegant typography.
- Balanced use of photographs.
- Clean navigation.
- Spacious layouts.
- Subtle animations.
- Mobile-first responsive design.

Suggested visual direction:

- Cream or off-white backgrounds.
- Muted saffron or warm gold accents.
- Dark brown or charcoal text.
- Elegant section headings.
- High-quality photographs.
- Simple, readable layouts.

Avoid:

- Excessive animations.
- Overcrowded sections.
- Unnecessary popups.
- Excessive gradients.
- Unrelated website features.

Do not invent Swamiji's photographs, biography, teachings, quotes or achievements.

Use only authentic content provided by the organization or available through the backend.

Where content is unavailable, display a suitable empty state rather than fabricated information.

## 5. Navigation

Create a consistent responsive navigation bar.

Include:

- Home
- About Swamiji
- Stories
- Articles
- Gallery
- Courses
- Donations
- Contact

Requirements:

- Responsive mobile navigation.
- Active page indication.
- Smooth navigation.
- Consistent header and footer.
- Accessible navigation controls.

## 6. Homepage

Create a complete homepage with the following sections.

### Hero Section

- Swamiji's authentic photograph.
- Name and introduction.
- Short welcoming message.
- Button to learn more.
- Button to explore courses.

### About Section

- Short biography.
- Introduction to Swamiji.
- Link to full profile.

### Stories Section

- Display recent published stories.
- Featured image.
- Title.
- Short description.
- Read more link.

### Articles Section

- Display recent published articles.
- Article image.
- Title.
- Short description.
- Read more link.

### Gallery Section

- Display selected photographs.
- Link to complete gallery.

### Courses Section

- Display selected published courses.
- Course image.
- Course title.
- Short description.
- Fee.
- View course button.

### Donation Section

- Introduce the donation initiatives.
- Display active donation schemes.
- Include a general donation option.

### Contact Section

- Display public contact information from the profile API.
- Provide appropriate contact links.

All homepage content must come from actual public APIs where applicable.

## 7. About Swamiji Page

Display:

- Full name.
- Profile photograph.
- Short introduction.
- Biography.
- Detailed introduction.
- Public contact information where appropriate.

Connect to:

`GET /api/v1/public/profile`

Handle missing or unavailable content gracefully.

## 8. Stories and Articles Pages

Create separate pages for stories and articles.

### Stories

Connect to:

- `GET /api/v1/public/stories`
- `GET /api/v1/public/stories/{slug}`

### Articles

Connect to:

- `GET /api/v1/public/articles`
- `GET /api/v1/public/articles/{slug}`

Features:

- Content cards.
- Featured images.
- Search.
- Pagination.
- Read more.
- Individual detail pages.

Only published content should be displayed.

## 9. Gallery Page

Connect to the existing public gallery APIs.

Display:

- Published albums.
- Album cover images.
- Album titles.
- Image collections.
- Captions.
- Image descriptions.

Features:

- Responsive image grid.
- Album navigation.
- Image lightbox.
- Previous and next image navigation.
- Accessible image descriptions.

Do not expose unpublished albums or private media files.

## 10. Courses Page

Connect to:

- `GET /api/v1/public/courses`
- `GET /api/v1/public/courses/{slug}`
- `GET /api/v1/public/courses/{slug}/batches`

Display:

- Course title.
- Course image.
- Short description.
- Detailed description.
- Duration.
- Course fee.
- Available fixed batches.

Each course should have a detail page.

Each batch should show:

- Batch name.
- Start date.
- End date.
- Start time.
- End time.
- Fee.
- Available seats.
- Registration eligibility.

Provide a clear registration button.

Do not show unpublished or unavailable courses.

Do not calculate available seats independently in JavaScript.

## 11. Course Registration Page

Connect to the Step 9 registration API.

Visitors should be able to:

1. Select a course.
2. Select an available fixed batch.
3. Enter full name.
4. Enter email.
5. Enter phone number.
6. Add optional details.
7. Review registration information.
8. Submit registration.
9. See registration number and payable amount.
10. Continue to payment.

Requirements:

- Validate required fields.
- Display backend validation errors.
- Prevent repeated submissions.
- Display loading states.
- Show reservation expiry time.
- Explain that the seat reservation is temporary until payment is completed.

Do not mark a registration as confirmed from frontend code.

## 12. Course Payment Page

Integrate with Step 10 Razorpay functionality.

Requirements:

- Use the existing payment order creation API.
- Load Razorpay Checkout using the official supported frontend integration.
- Use only the public Razorpay key ID.
- Never expose the secret key.
- Submit payment verification to the backend.
- Handle success, failure and cancellation.
- Display payment status.
- Redirect to suitable success or failure pages.

Important:

- Do not trust the browser's payment success callback alone.
- The backend must verify payment signatures and webhooks.
- Show confirmed registration status only after backend verification.
- Handle delayed webhook confirmation safely.

Use Razorpay Test Mode during development.

## 13. Donations Page

Create a donation landing page.

Include:

### General Donation

Visitors should be able to donate without choosing a scheme.

### Donation Schemes

Display active schemes with:

- Scheme title.
- Image.
- Description.
- Optional goal amount.
- Total successful contributions where available.
- Donate button.

Connect to the existing public donation scheme APIs.

Do not invent donation schemes or contribution figures.

## 14. Donation Payment Workflow

Connect to Step 11 donation APIs.

Workflow:

1. Visitor selects general donation or a specific scheme.
2. Visitor enters donor name.
3. Visitor enters email and phone.
4. Visitor chooses anonymous donation if desired.
5. Visitor enters donation amount.
6. Visitor reviews the information.
7. Frontend submits donation creation.
8. Backend creates the donation record.
9. Frontend requests Razorpay order creation.
10. Razorpay Checkout opens.
11. Payment verification is submitted to the backend.
12. Display verified donation status.
13. Provide receipt information when available.

Requirements:

- Use server-calculated amounts.
- Never expose gateway secrets.
- Never mark donations successful using frontend state alone.
- Respect anonymous donor preferences.
- Handle failed and pending payments properly.

## 15. Contact Page

Create a contact page using public profile information.

Include:

- Contact email.
- Contact phone.
- Address.
- Website details.

Use proper email and telephone links.

Do not invent contact details.

Do not create a non-functional contact form. If no contact submission API exists, provide available contact links instead.

## 16. Common Frontend Components

Create reusable components using plain JavaScript:

- Header.
- Footer.
- Navigation.
- Buttons.
- Cards.
- Content grids.
- Forms.
- Modals.
- Loading indicators.
- Error messages.
- Empty states.
- Pagination.
- Search controls.
- Image lightbox.
- Payment status messages.

Keep the design consistent across all pages.

## 17. API Integration

Create a centralized API service layer.

Requirements:

- Configure the FastAPI base URL centrally.
- Use `fetch()`.
- Follow actual API response structures.
- Handle HTTP errors consistently.
- Handle loading states.
- Handle missing data.
- Avoid duplicate API code.
- Never hardcode secret keys.
- Avoid fake or static business data.

If a backend API is missing or incomplete, document the dependency instead of creating a fake working interface.

## 18. Security and Accessibility

Implement:

- Safe DOM rendering.
- Avoid unsafe `innerHTML` with untrusted data.
- Input validation.
- Safe payment handling.
- No secret credentials in frontend files.
- Accessible form labels.
- Keyboard navigation.
- Image alt text.
- Proper button semantics.
- Responsive layouts.
- Appropriate error messages.

Do not assume hiding a frontend element provides security.

All sensitive operations must be enforced by the backend.

## 19. Testing

Test:

1. Homepage content loading.
2. Profile API integration.
3. Stories listing and detail pages.
4. Articles listing and detail pages.
5. Gallery albums and images.
6. Course listing.
7. Course detail.
8. Batch selection.
9. Course registration.
10. Payment workflow using Razorpay Test Mode.
11. General donation.
12. Scheme-specific donation.
13. Donation payment workflow.
14. Receipt information.
15. Search and pagination.
16. Mobile navigation.
17. Responsive design.
18. Backend error handling.
19. Empty states.
20. Broken image handling.

Test with actual development APIs.

Do not use fake payment success responses.

## 20. Documentation

Create:

`docs/VISITOR_FRONTEND.md`

Document:

- Website structure.
- Homepage sections.
- Page descriptions.
- API integrations.
- Registration workflow.
- Payment workflow.
- Donation workflow.
- How to run the visitor website.
- Testing instructions.

Update:

- `DEVELOPMENT_PROGRESS.md`
- `MODULE_STATUS.md`
- `README.md`

## 21. Strict Development Boundaries

Do not rebuild the backend.

Do not modify working APIs unnecessarily.

Do not introduce React, Vue, Angular, Node.js or paid frontend services.

Do not add unrelated features such as social networking, chat systems, merchandise stores or unnecessary user accounts.

Keep the website focused on Swamiji's profile, stories, teachings, gallery, courses, donations and contact information.

## 22. Final Completion Report

After completing Step 13, provide:

1. Files created.
2. Files modified.
3. Pages implemented.
4. Homepage sections implemented.
5. Public API integrations.
6. Registration workflow.
7. Razorpay payment workflow.
8. Donation workflow.
9. Responsive design status.
10. Tests executed and actual results.
11. Missing APIs or incomplete features.
12. Instructions to run the visitor website.
13. Confirmation that the admin website and backend still work.

**Important:** Do not claim a feature works unless it has been implemented and tested. Do not proceed to Step 14 until Step 13 is complete.