# Project Status

Last updated: current MVP workspace state.

## Overall Status

MVP 1 is implemented and locally runnable.

The app supports public product pages, album creation, member invitation, co-admin promotion, local photo upload, manual newsletter generation, fixed format selection, editing, preview, PDF download, local send fallback, and send history.

## Implemented

- Flask app structure.
- SQLite database models.
- Public Life Lately home page.
- Public tutorial page.
- Public about page.
- Life Lately branding.
- Tagline: `Proof We Left the House`.
- Local authentication.
- Album creation.
- Required Google Drive folder link on album creation.
- Admin role assignment.
- Member invitations by name and email.
- Promotion of another active member to admin.
- Invite link copy button.
- Member list showing names only.
- Month/year selection.
- Local storage fallback for photo uploads.
- Upload status counts.
- Admin/member access control.
- Manual newsletter naming.
- Five fixed non-AI newsletter formats.
- Newsletter generation.
- Newsletter editing.
- Album-page newsletter preview.
- Full newsletter view.
- Newsletter PDF download.
- Local Gmail send fallback.
- Send history with recipient check marks.
- Album deletion by admin.
- Palette-based UI redesign.
- Adult-friendly typography.
- PythonAnywhere deployment guide.
- Seed data.
- Local setup documentation.

## Non-AI Status

The current app does not use AI.

- No generated captions.
- No generated intros.
- No AI-assisted layout decisions.
- No AI photo selection.
- Admins choose formats and write/edit copy manually.

## Partially Implemented

- Google Drive integration:
  - The album stores a required Drive destination link.
  - The Drive service boundary exists.
  - Actual Google Drive folder creation/upload calls are still TODO.

- Gmail integration:
  - The Gmail service boundary exists.
  - Local send fallback records send history.
  - Actual Gmail API send call is still TODO.

- Database migration:
  - Local schema upgrades are handled inside `app.py`.
  - Production-grade Alembic migrations are not yet added.

## Not Yet Implemented

- Real Google OAuth connection flow.
- Encrypted token storage.
- Real Google Drive uploads.
- Real Gmail sends.
- Password reset.
- Email verification.
- Automated tests.
- Per-photo edit/delete tools.
- Background jobs.
- Production deployment config.
- Admin demotion.
- Ownership transfer.
- Member removal.

## Known Local Review Ports

Several local Flask development servers may have been started during review because older sandboxed processes could not be stopped from inside the tool session.

Use the latest server URL provided in the chat for visual review. If the displayed app seems stale, stop old Flask processes manually and restart:

```bash
source .venv/bin/activate
flask --app app.py run
```

## Recommended Next Step

Commit the MVP to GitHub, then choose the next development track:

- PythonAnywhere deployment.
- Production Google Drive integration.
- Production Gmail integration.
- Automated tests and migrations.
