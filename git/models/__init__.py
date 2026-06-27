from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

from .entities import (  # noqa: E402,F401
    Album,
    AlbumMember,
    EmailSendHistory,
    MonthlyFolder,
    Newsletter,
    NewsletterSection,
    PhotoUpload,
    User,
)
