# Implementation Plan

## Phase 1: Project Foundation

- Create Flask application structure.
- Add Jinja templates and static CSS.
- Configure SQLite through SQLAlchemy.
- Add `.env.example`, `requirements.txt`, `.gitignore`, and README.
- Add seed data for local testing.

Status: complete.

## Phase 2: Product Pages

- Public home page at `/`.
- Public tutorial page at `/tutorial`.
- Public about page at `/about`.
- Life Lately branding.
- Tagline: `Proof We Left the House`.

Status: complete.

## Phase 3: Data Model

Create tables for:

- Users.
- Albums.
- Album members.
- Monthly folders.
- Photo uploads.
- Newsletters.
- Newsletter sections.
- Email send history.

Additional fields:

- `Album.google_drive_url`
- `AlbumMember.display_name`
- `Newsletter.template_style`

Status: complete.

## Phase 4: Authentication And Authorization

- Register users.
- Log users in and out.
- Load current user on each request.
- Add route decorators for login, album member, and album admin checks.
- Enforce admin-only behavior in backend routes.

Status: complete.

## Phase 5: Album And Member Flow

- Create album.
- Require Google Drive destination link during album creation.
- Assign creator as admin.
- Invite users by name and email.
- Join album through invite link.
- Display member names only.
- Copy invite link from admin tools.
- Promote another active member to admin.

Status: complete.

## Phase 6: Photo Upload Flow

- Select month/year.
- Ensure monthly folder record exists.
- Ensure member folder record exists.
- Upload photos to current user's folder.
- Store upload metadata.
- Show admin all photos.
- Show members only their own photos.

Status: complete. Google Drive upload is available when credentials are configured; local fallback remains available for development.

## Phase 7: Newsletter Flow

- Admin names newsletter before generation.
- Admin chooses one of five fixed formats.
- Generate one section per active member.
- Use captions when provided.
- Leave missing captions blank for admin editing.
- Edit title, format, intro, sections, and closing note.
- Preview newsletter on album page.
- Open full newsletter in new tab.
- Download PDF.
- Send through local Gmail fallback.
- Store send history.

Status: complete.

## Phase 8: Newsletter Formats

Implemented fixed non-AI formats:

- Newspaper Gazette.
- Scrapbook Collage.
- Postcard Stack.
- Contact Sheet.
- Field Notes.

The current visual direction uses a newspaper-style masthead with horizontal member sections and adaptive photo layouts for 1-15 uploaded photos.

Status: complete.

## Phase 9: UI Refresh

- Apply the selected palette:
  - Terracotta `#974315`.
  - Azul Golfinho `#788990`.
  - Bege Rose `#E3D6C5`.
  - Perola `#F0EDE4`.
  - Verde Claro `#8D957E`.
- Use adult-friendly typography:
  - Fraunces for brand and headings.
  - Inter for body and UI.
- Improve admin tools layout.
- Wrap long invite and Drive links.
- Add newsletter preview section to album page.

Status: complete.

## Phase 10: Production Integrations

- Replace local Gmail fallback with Gmail API sends.
- Add per-admin token storage and OAuth connection flow.
- Add robust migrations and deployment configuration.

Status: partially complete. Google Drive folder creation and photo upload are implemented through `services/drive_service.py`; Gmail sending and production token storage remain future work.
