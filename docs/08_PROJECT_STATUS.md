# Project Status

Last updated: current Life Lately workspace state.

## Overall Status

The first working Life Lately version is implemented and locally runnable.

The app supports public product pages, album creation, member invitation, co-admin promotion, Google Drive-ready photo upload, manual newsletter generation, fixed format selection, editing, preview, PDF download, local send fallback, and send history.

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
- Google Drive folder creation and photo uploads when Google credentials are configured.
- Local storage fallback for development.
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

Commit Life Lately to GitHub, then choose the next development track:

- PythonAnywhere deployment.
- Production Gmail integration.
- Automated tests and migrations.
