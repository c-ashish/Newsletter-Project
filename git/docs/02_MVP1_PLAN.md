# MVP 1 Plan

MVP 1 proves the end-to-end Life Lately workflow for a private friends newsletter.

## Included Scope

- Public home page.
- Public tutorial page.
- Public about page.
- Local account registration and login.
- Album creation.
- Required Google Drive folder link on album creation.
- Album creator becomes admin.
- Admin can promote another active member to admin.
- Invite members by name and email.
- Invite link copying.
- Member list showing names only.
- Month/year selection.
- Monthly folder creation through the storage service boundary.
- Member-specific upload folders through the storage service boundary.
- Photo uploads.
- Admin upload visibility across all members.
- Regular member visibility limited to their own uploads.
- Newsletter naming before generation.
- Fixed newsletter format picker.
- Five non-AI newsletter formats:
  - Newspaper Gazette.
  - Scrapbook Collage.
  - Postcard Stack.
  - Contact Sheet.
  - Field Notes.
- Blank caption areas for the admin to edit when captions are missing.
- Newsletter editing.
- Newsletter preview on the album page.
- Full newsletter view in a new tab.
- PDF download for newsletter content.
- Local fallback email sending.
- Send history with recipient check marks.
- Admin-only album deletion.
- Backend access control for admin and member actions.

## Non-AI Product Rule

MVP 1 does not use AI.

- No generated captions.
- No generated intros.
- No generated layout decisions.
- No AI-based photo selection.
- Admins choose formats and write/edit copy manually.

## Out Of Scope For MVP 1

- Real Google Drive file upload.
- Real Gmail API sending.
- OAuth token storage per user/admin.
- Password reset.
- Email verification.
- Rich per-photo editing.
- Background job processing.
- Production database migrations.
- Automated test suite.
- Admin demotion and ownership transfer.

## MVP 1 Success Criteria

- A public visitor can learn what Life Lately does without logging in.
- A new admin can create an album only after providing a Google Drive folder link.
- An admin can invite members with names and emails.
- An admin can promote another active member to admin.
- A member can upload photos to the selected month.
- An admin can see upload status and photos.
- A generated newsletter contains one section per active member.
- An admin can choose a newsletter format.
- An admin can edit, preview, open, download, and send a newsletter.
- Send history is saved and visible for the selected month.
- Regular members cannot access admin-only routes by direct URL.

## Current MVP Runtime Behavior

The app currently uses `USE_LOCAL_GOOGLE_FALLBACK=true`, so uploaded files are saved under:

```text
static/uploads/
```

Email sends are recorded as local send events with status such as `sent-local`.
