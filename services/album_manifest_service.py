from datetime import datetime


def album_manifest(album):
    return {
        "exported_at": datetime.utcnow().isoformat(timespec="seconds") + "Z",
        "album": {
            "id": album.id,
            "name": album.name,
            "description": album.description,
            "google_drive_url": album.google_drive_url,
            "drive_folder_id": album.drive_folder_id,
            "created_at": album.created_at.isoformat() if album.created_at else None,
        },
        "members": [
            {
                "id": member.id,
                "name": member.name_for_display,
                "email": member.email,
                "role": member.role,
                "status": member.status,
                "drive_folder_id": member.drive_folder_id,
            }
            for member in album.members
        ],
        "monthly_folders": [
            {
                "id": folder.id,
                "year": folder.year,
                "month": folder.month,
                "drive_folder_id": folder.drive_folder_id,
                "uploads": [
                    {
                        "id": upload.id,
                        "user_id": upload.user_id,
                        "user_name": upload.user.name if upload.user else None,
                        "original_filename": upload.original_filename,
                        "stored_filename": upload.filename,
                        "caption": upload.caption,
                        "drive_file_id": upload.drive_file_id,
                        "public_url": upload.public_url,
                        "created_at": upload.created_at.isoformat() if upload.created_at else None,
                    }
                    for upload in folder.uploads
                ],
            }
            for folder in album.monthly_folders
        ],
        "newsletters": [
            {
                "id": newsletter.id,
                "year": newsletter.year,
                "month": newsletter.month,
                "title": newsletter.title,
                "status": newsletter.status,
                "template_style": newsletter.template_style,
                "updated_at": newsletter.updated_at.isoformat() if newsletter.updated_at else None,
            }
            for newsletter in album.newsletters
        ],
    }
