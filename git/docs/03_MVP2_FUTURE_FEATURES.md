# MVP 2 Future Features

MVP 2 should convert the local MVP into a more production-ready Life Lately product with real integrations, stronger account management, better album controls, and richer manual editing.

## Google Drive Integration

- Implement OAuth connection flow for album admins.
- Store encrypted OAuth tokens.
- Validate the required Google Drive folder link.
- Extract the Drive folder ID from the provided link.
- Create album/month/member folder structures in Drive.
- Upload photo files to the correct Drive folder.
- Store Google Drive file IDs and shareable URLs.
- Reconcile local database records with Drive folder contents.
- Show real Drive connection and storage status inside each album.

## Gmail Integration

- Implement Gmail API send using the narrow Gmail send scope.
- Send the newsletter as one email to all active album members.
- Support reply-to configuration.
- Store Gmail message ID.
- Improve error handling and retry behavior.
- Add test-send-to-admin before final publish.

## Newsletter Editing

- Per-photo caption editing.
- Per-photo show/hide controls.
- Drag-and-drop photo ordering.
- Drag-and-drop section ordering.
- More fixed non-AI newsletter formats.
- Format recommendations based on simple photo counts, not AI.
- Reusable intro prompts and examples for admins to adapt manually.
- Draft autosave.

## User And Album Management

- Password reset.
- Email verification.
- Invite expiration.
- Resend invites.
- Remove members.
- Admin demotion.
- Transfer album ownership.
- Album settings page.
- Member upload deadlines.

## Production Readiness

- PostgreSQL database.
- Alembic migrations.
- Automated tests for permissions and newsletter generation.
- Background jobs for Drive uploads and email sends.
- Production logging and error monitoring.
- Rate limiting.
- File validation and virus scanning.
- Deployment scripts for Render, Railway, or PythonAnywhere.

## Nice-To-Have Features

- Monthly reminder emails.
- Upload deadline reminders.
- Shared private archive page.
- Download all photos for a month.
- Mobile-first upload flow.
- Photo reactions or comments.
