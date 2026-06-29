# Core Idea

Life Lately is a private web app for friend groups to collect monthly photos and turn them into a memorable newsletter.

The product tagline is:

```text
Proof We Left the House
```

The app is intentionally non-AI. It does not write captions, generate intros, choose images, or make creative decisions for the user. Admins choose the newsletter name, pick a fixed format, and edit the wording themselves.

## Problem

Friend groups take photos everywhere, but those photos usually disappear into camera rolls, group chats, and scattered cloud folders. A month later, it is hard to remember what happened, who uploaded what, and which photos are worth keeping.

## Product Goal

Life Lately gives friend groups a low-pressure monthly ritual:

- Create an album.
- Invite friends.
- Collect photos by month and member.
- Pick a newsletter format.
- Edit the recap manually.
- Send one combined memory email.

The product should feel:

- Chill, social, and memorable.
- Useful for adults in their 20s-40s.
- More like a shared scrapbook than corporate software.
- Private by default.
- Simple enough for non-technical users.

## Public Pages

The web app has a public product layer:

- Home page: product promise, tagline, features, and how it works.
- Tutorial page: step-by-step workflow for creating albums and newsletters.
- About page: product story and positioning.

The Life Lately logo links to the public home page, not the login page.

## Primary Users

- Album admin: creates the album, invites friends, manages members, generates and sends newsletters.
- Co-admin: another active album member promoted by an admin, with the same album-level admin access.
- Regular member: joins an album and uploads their own photos.

## Current Product Promise

An admin can create an album, collect monthly uploads, choose a fixed newsletter format, edit the draft, preview it, download a PDF, and record a send event.

Life Lately asks for a Google Drive destination when an album is created. When Google Drive is enabled, the app creates album, month, and member folders in Drive and uploads photos into the right member folder. Local file storage remains available only as a development fallback.

## Core Objects

- User: a person with a local account.
- Album: a shared photo collection with a required Google Drive destination link.
- Album member: a user or invited email address with a role.
- Monthly folder: a year/month collection inside an album.
- Photo upload: an uploaded image plus optional user-provided caption.
- Newsletter: a monthly draft or sent email with a selected format.
- Newsletter section: one member’s highlight section.
- Email send history: record of sent newsletters, recipients, and status.
