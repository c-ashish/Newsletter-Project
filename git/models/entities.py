from datetime import datetime
from secrets import token_urlsafe

from werkzeug.security import check_password_hash, generate_password_hash

from . import db


class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)
    email = db.Column(db.String(255), nullable=False, unique=True, index=True)
    password_hash = db.Column(db.String(255), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    memberships = db.relationship("AlbumMember", back_populates="user", cascade="all, delete-orphan")
    uploads = db.relationship("PhotoUpload", back_populates="user", cascade="all, delete-orphan")

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)


class Album(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(180), nullable=False)
    description = db.Column(db.Text, default="")
    google_drive_url = db.Column(db.String(500), nullable=False, default="")
    drive_folder_id = db.Column(db.String(255))
    drive_metadata_file_id = db.Column(db.String(255))
    invite_token = db.Column(db.String(80), unique=True, default=lambda: token_urlsafe(24))
    created_by_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    creator = db.relationship("User")
    members = db.relationship("AlbumMember", back_populates="album", cascade="all, delete-orphan")
    monthly_folders = db.relationship("MonthlyFolder", back_populates="album", cascade="all, delete-orphan")
    newsletters = db.relationship("Newsletter", back_populates="album", cascade="all, delete-orphan")


class AlbumMember(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    album_id = db.Column(db.Integer, db.ForeignKey("album.id"), nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=True)
    display_name = db.Column(db.String(120))
    email = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(20), default="member")
    status = db.Column(db.String(20), default="invited")
    drive_folder_id = db.Column(db.String(255))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    album = db.relationship("Album", back_populates="members")
    user = db.relationship("User", back_populates="memberships")

    __table_args__ = (db.UniqueConstraint("album_id", "email", name="uq_album_member_email"),)

    @property
    def name_for_display(self):
        if self.display_name:
            return self.display_name
        if self.user:
            return self.user.name
        return self.email.split("@", 1)[0]


class MonthlyFolder(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    album_id = db.Column(db.Integer, db.ForeignKey("album.id"), nullable=False)
    year = db.Column(db.Integer, nullable=False)
    month = db.Column(db.Integer, nullable=False)
    drive_folder_id = db.Column(db.String(255))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    album = db.relationship("Album", back_populates="monthly_folders")
    uploads = db.relationship("PhotoUpload", back_populates="monthly_folder", cascade="all, delete-orphan")

    __table_args__ = (db.UniqueConstraint("album_id", "year", "month", name="uq_album_month"),)


class PhotoUpload(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    album_id = db.Column(db.Integer, db.ForeignKey("album.id"), nullable=False)
    monthly_folder_id = db.Column(db.Integer, db.ForeignKey("monthly_folder.id"), nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)
    filename = db.Column(db.String(255), nullable=False)
    original_filename = db.Column(db.String(255), nullable=False)
    caption = db.Column(db.Text, default="")
    drive_file_id = db.Column(db.String(255))
    public_url = db.Column(db.String(500))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    user = db.relationship("User", back_populates="uploads")
    monthly_folder = db.relationship("MonthlyFolder", back_populates="uploads")


class Newsletter(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    album_id = db.Column(db.Integer, db.ForeignKey("album.id"), nullable=False)
    year = db.Column(db.Integer, nullable=False)
    month = db.Column(db.Integer, nullable=False)
    title = db.Column(db.String(255), nullable=False)
    intro = db.Column(db.Text, default="")
    closing_note = db.Column(db.Text, default="")
    template_style = db.Column(db.String(40), default="gazette")
    status = db.Column(db.String(20), default="draft")
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    album = db.relationship("Album", back_populates="newsletters")
    sections = db.relationship("NewsletterSection", back_populates="newsletter", cascade="all, delete-orphan")
    send_history = db.relationship("EmailSendHistory", back_populates="newsletter", cascade="all, delete-orphan")


class NewsletterSection(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    newsletter_id = db.Column(db.Integer, db.ForeignKey("newsletter.id"), nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)
    heading = db.Column(db.String(255), nullable=False)
    body = db.Column(db.Text, default="")
    sort_order = db.Column(db.Integer, default=0)

    newsletter = db.relationship("Newsletter", back_populates="sections")
    user = db.relationship("User")


class EmailSendHistory(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    album_id = db.Column(db.Integer, db.ForeignKey("album.id"), nullable=False)
    newsletter_id = db.Column(db.Integer, db.ForeignKey("newsletter.id"), nullable=False)
    year = db.Column(db.Integer, nullable=False)
    month = db.Column(db.Integer, nullable=False)
    sent_at = db.Column(db.DateTime, default=datetime.utcnow)
    recipients = db.Column(db.Text, nullable=False)
    status = db.Column(db.String(40), nullable=False)
    provider_message_id = db.Column(db.String(255))
    error = db.Column(db.Text)

    newsletter = db.relationship("Newsletter", back_populates="send_history")
