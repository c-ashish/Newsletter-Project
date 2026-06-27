# Tech Architecture

## Stack

- Python.
- Flask.
- Jinja2 templates.
- SQLite for MVP database.
- SQLAlchemy ORM.
- Bootstrap plus custom CSS.
- Local file storage fallback.
- Google Drive API service boundary.
- Gmail API service boundary.

## Repository Structure

```text
.
├── app.py
├── requirements.txt
├── README.md
├── .env.example
├── .env.pythonanywhere.example
├── deployment/
├── docs/
├── models/
├── routes/
├── services/
├── scripts/
├── static/
└── templates/
```

## Application Entry Point

`app.py` creates the Flask app, initializes SQLAlchemy, registers route blueprints, and runs local schema checks.

Blueprints:

- `routes/auth.py`
- `routes/albums.py`
- `routes/newsletters.py`
- `routes/pages.py`

## Public Pages

Routes:

- `/`
- `/tutorial`
- `/about`

Templates:

- `templates/pages/home.html`
- `templates/pages/tutorial.html`
- `templates/pages/about.html`

## Models

Defined in `models/entities.py`:

- `User`
- `Album`
- `AlbumMember`
- `MonthlyFolder`
- `PhotoUpload`
- `Newsletter`
- `NewsletterSection`
- `EmailSendHistory`

Important MVP fields:

- `Album.google_drive_url`
- `AlbumMember.display_name`
- `Newsletter.template_style`

## Services

`services/authz.py`

- Login and role decorators.
- Album membership checks.

`services/drive_service.py`

- Local fallback folder creation.
- Local photo saving.
- Future Google Drive API replacement point.

`services/gmail_service.py`

- Local email-send fallback.
- Future Gmail API replacement point.

`services/newsletter_builder.py`

- Newsletter draft generation.
- Member sections.
- Manual caption behavior.

`services/newsletter_presenter.py`

- Converts real newsletter models into template data.
- Provides sample newsletter data.
- Generates two-letter newsletter initials.

`services/pdf_service.py`

- Lightweight PDF generation for newsletter text content.

## Non-AI Architecture

Life Lately currently does not use AI.

- Captions are not generated.
- Intros are not generated.
- Admins choose fixed layout formats.
- Missing captions stay blank.
- Admins write all final copy manually.

## Newsletter Formats

The newsletter template uses:

- Newspaper-style masthead.
- Top-left two-letter logo.
- Black-only text.
- White/light gray paper background.
- Colorful photos.
- Horizontal member sections.
- Adaptive photo grids for 1-15 images.

Fixed formats:

- Newspaper Gazette.
- Scrapbook Collage.
- Postcard Stack.
- Contact Sheet.
- Field Notes.

## Current Storage Behavior

Albums store a required Google Drive folder URL, but photo files are still saved locally while `USE_LOCAL_GOOGLE_FALLBACK=true`.

Local upload path pattern:

```text
static/uploads/<album_folder>/<year_month>/<member_name>/<generated_filename>
```

## Email Behavior

When local fallback is enabled, sending a newsletter creates an `EmailSendHistory` record with a local status such as `sent-local`.

Production Gmail sending should be implemented inside `services/gmail_service.py`.

## Deployment Architecture

GitHub should be used for code hosting only. This app needs a Python backend host.

Recommended hosts:

- PythonAnywhere.
- Render.
- Railway.
- Fly.io.

Production recommendations:

- Use PostgreSQL instead of SQLite.
- Use Alembic migrations.
- Store secrets in host environment variables.
- Use real Google OAuth token storage.
- Serve static/user-uploaded files through Drive or object storage.
- Run with Gunicorn or a production WSGI server where supported.
