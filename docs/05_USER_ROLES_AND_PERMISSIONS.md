# User Roles And Permissions

The app has two album-level roles: admin and regular member.

Permissions are enforced in backend route decorators, not only by hiding UI buttons.

## Admin

The user who creates an album becomes the album admin by default.

Admins can:

- Create albums.
- Provide the album Google Drive destination link.
- Invite users by name and email.
- Promote another active album member to admin.
- Copy the album invite link.
- Upload photos.
- View all users' uploads in the album.
- View member upload counts.
- Generate newsletters.
- Choose a newsletter format.
- Edit newsletter title, intro, sections, notes, captions, and closing note.
- Preview newsletters.
- Open full newsletters.
- Download newsletter PDF files.
- Send newsletters.
- View send history.
- Delete albums.

Admins cannot:

- Bypass login.
- Access albums they do not belong to.

## Co-Admin

A co-admin is an active album member promoted by an existing admin.

Co-admins can do the same album-level admin actions as the original creator.

Not yet implemented:

- Admin demotion.
- Ownership transfer.
- Creator-only controls.

## Regular Member

Regular members can:

- Join an invited album.
- Upload photos for themselves.
- View their own uploads.
- See member names and upload counts.

Regular members cannot:

- Delete albums.
- Invite users.
- Promote admins.
- Edit album settings.
- Edit other users' uploads.
- View other users' photos.
- Generate newsletters.
- Edit newsletters.
- Preview final email pages.
- Send newsletters.
- Download newsletter PDFs from admin routes.

## Backend Enforcement

The authorization layer lives in:

```text
services/authz.py
```

Important decorators:

- `login_required`: requires a logged-in user.
- `require_album_member`: requires active album membership.
- `require_album_admin`: requires active album membership with admin role.

Admin-only routes use `require_album_admin`, including invite, promote admin, delete, newsletter generation, newsletter editing, full newsletter preview, PDF download, and sending.

Member routes use `require_album_member`, including album detail and photo upload.

## Data Visibility Rules

Photo visibility:

- Admins see all uploads for the selected album/month.
- Regular members see only their own uploads.

Member list:

- Displays member names only.
- Shows an admin badge for admins.
- Does not display email addresses in the members pane.

Google Drive status:

- Visible inside the current album page only.
- Based on the album’s stored Drive destination link and current Drive configuration.

Send history:

- Shows send records for the selected month.
- Displays check marks next to members included in the sent recipient list.
