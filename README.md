# Life Lately

Life Lately is a Flask app for collecting monthly highlight photos from a friend group, organizing them by album/month/member, and turning them into a manual, admin-edited newsletter.

Tagline:

```text
Proof We Left the House
```

## Product Principles

- No AI is required or used.
- Admins choose newsletter formats manually.
- Admins write and edit all newsletter copy manually.
- Missing captions stay blank for admin editing.
- Photos stay organized by album, month, and member.

## Current Stack

- Python
- Flask
- Jinja2 templates
- SQLite database
- SQLAlchemy ORM
- Bootstrap plus custom CSS
- Google Drive API for album folders and photo uploads
- Local file storage fallback for quick development
- Gmail API service boundary

## Local Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
flask --app app.py init-db
python scripts/seed.py
flask --app app.py run
```

Open:

```text
http://127.0.0.1:5000
```

Seed accounts:

- `disha@example.com` / `password123` admin
- `maya@example.com` / `password123` member

## Public Pages

- `/` public home page
- `/tutorial` workflow tutorial
- `/about` product story
- `/newsletter/sample` sample newsletter format picker

## Current Features

- Register and log in.
- Public product pages.
- Create albums.
- Album creation requires a Google Drive folder link.
- Creator becomes album admin automatically.
- Admin can invite users by name and email.
- Admin can promote another active member to admin.
- Admin can copy invite link.
- Members can join albums.
- Members can upload photos.
- Regular members can view only their own uploads.
- Admins can view all uploads.
- Admins can name newsletters before generation.
- Admins can choose one of five fixed newsletter formats.
- Admins can edit newsletter title, format, intro, member notes, and closing note.
- Admins can preview newsletter on the album page.
- Admins can open full newsletter in a new tab.
- Admins can download newsletter PDF.
- Admins can send newsletters through the configured email service path.
- Send history is stored.
- Admin-only album deletion.
- Backend access control blocks direct URL access to admin routes.

## Newsletter Formats

Fixed non-AI formats:

- Newspaper Gazette
- Scrapbook Collage
- Postcard Stack
- Contact Sheet
- Field Notes

The newsletter design uses:

- Newspaper-style masthead
- Top-left two-letter initials/logo
- Black text only
- White/light gray paper background
- Colorful photos
- Horizontal member sections
- Adaptive photo grids for 1-15 photos per member

## Current Storage Behavior

When Google Drive is enabled with `USE_LOCAL_GOOGLE_FALLBACK=false`, Life Lately creates album, month, and member folders in the Google Drive destination selected during album creation. The Drive folder must give edit access to the Google account connected to Life Lately. Uploaded photos are sent to the current member's monthly folder, and Drive file links are stored with the upload records. Life Lately also writes `life_lately_album_data.json` into the album Drive folder so album data lives with the photos.

For quick local development without Google credentials, uploaded photos can still be saved locally:

```text
static/uploads/
```

## Google Drive API Setup

1. Create a project in Google Cloud Console.
2. Enable Google Drive API.
3. Configure OAuth consent screen.
4. Create OAuth credentials for a web app or desktop app.
5. Download the client secrets JSON and place it at the path in `GOOGLE_CLIENT_SECRETS_FILE`.
6. Add this authorized redirect URI to the OAuth client for local testing:

```text
http://localhost:5000/google-drive/callback
```

7. Create a Drive token locally:

```bash
python scripts/create_google_token.py
```

8. Set `USE_LOCAL_GOOGLE_FALLBACK=false`.
9. Optionally set `GOOGLE_DRIVE_MAKE_FILES_PUBLIC=true` so uploaded photos can render in newsletter previews and emails.

Album creation still asks for a Google Drive folder link. Life Lately creates its album/month/member folders inside that destination.

## Gmail API Setup

1. Enable Gmail API in Google Cloud Console.
2. Add the Gmail send scope to the OAuth consent screen.
3. Reuse the OAuth client secrets file.
4. Store the OAuth token at `GOOGLE_TOKEN_FILE`.
5. Set `GMAIL_SENDER_EMAIL`.
6. Keep `USE_LOCAL_GOOGLE_FALLBACK=true` while using local email logging. Gmail sending can be enabled separately inside `services/gmail_service.py`.

For production, request the narrow Gmail send scope and send through `users().messages().send(userId="me", body=...)`.

## Deployment Notes

Do not deploy this backend to GitHub Pages. GitHub Pages serves static sites and cannot run Flask, SQLite writes, uploads, Google OAuth flows, or email sending.

PythonAnywhere free is a good first hosting option for a small friends group. See:

```text
docs/PYTHONANYWHERE_DEPLOYMENT.md
```

Other backend hosts:

- Render
- Railway
- Fly.io
- VPS

For production, prefer PostgreSQL over SQLite.

## Environment Variables

See:

```text
.env.example
.env.pythonanywhere.example
```

## Future Improvements

- Google OAuth token storage per album/admin.
- Real Gmail API send.
- Password reset and email verification.
- Per-photo edit/delete tools.
- Admin demotion and ownership transfer.
- Background jobs for large email sends.
- Automated tests for permissions and newsletter generation.
- Alembic migrations.
