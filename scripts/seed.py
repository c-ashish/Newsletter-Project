import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1]))

from app import create_app
from models import db
from models.entities import Album, AlbumMember, User
from services.drive_service import DriveService


def user(name, email, password):
    existing = User.query.filter_by(email=email).first()
    if existing:
        return existing
    person = User(name=name, email=email)
    person.set_password(password)
    db.session.add(person)
    db.session.flush()
    return person


def run():
    app = create_app()
    with app.app_context():
        db.create_all()
        admin = user("Disha", "disha@example.com", "password123")
        maya = user("Maya", "maya@example.com", "password123")
        album = Album.query.filter_by(name="June Friend Dispatch").first()
        if not album:
            drive = DriveService()
            album = Album(
                name="June Friend Dispatch",
                description="A sample album for testing the monthly flow.",
                created_by_id=admin.id,
                google_drive_url="https://drive.google.com/drive/folders/sample",
                drive_folder_id=drive.create_album_folder("June_Friend_Dispatch_2026_06"),
            )
            db.session.add(album)
            db.session.flush()
            db.session.add(
                AlbumMember(
                    album_id=album.id,
                    user_id=admin.id,
                    display_name=admin.name,
                    email=admin.email,
                    role="admin",
                    status="active",
                )
            )
            db.session.add(
                AlbumMember(
                    album_id=album.id,
                    user_id=maya.id,
                    display_name=maya.name,
                    email=maya.email,
                    role="member",
                    status="active",
                )
            )
        db.session.commit()
        print("Seeded users: disha@example.com / maya@example.com, password: password123")


if __name__ == "__main__":
    run()
