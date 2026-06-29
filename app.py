import os

from dotenv import load_dotenv
from flask import Flask, render_template
from sqlalchemy import inspect, text

from models import db
from routes.albums import albums_bp
from routes.auth import auth_bp
from routes.newsletters import newsletters_bp
from routes.pages import pages_bp


load_dotenv()


def create_app():
    app = Flask(__name__)
    app.config["SECRET_KEY"] = os.getenv("SECRET_KEY", "dev-secret-key")
    app.config["SQLALCHEMY_DATABASE_URI"] = os.getenv("DATABASE_URL", "sqlite:///newsletter.db")
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
    app.config["MAX_CONTENT_LENGTH"] = 25 * 1024 * 1024
    app.config["UPLOAD_FOLDER"] = os.getenv("LOCAL_STORAGE_ROOT", "static/uploads")

    db.init_app(app)

    with app.app_context():
        db.create_all()
        ensure_schema()

    app.register_blueprint(auth_bp)
    app.register_blueprint(albums_bp)
    app.register_blueprint(newsletters_bp)
    app.register_blueprint(pages_bp)

    @app.get("/")
    def index():
        return render_template("pages/home.html")

    @app.cli.command("init-db")
    def init_db():
        db.create_all()
        print("Database initialized.")

    return app


def ensure_schema():
    inspector = inspect(db.engine)
    if "album_member" in inspector.get_table_names():
        columns = {column["name"] for column in inspector.get_columns("album_member")}
        if "display_name" not in columns:
            db.session.execute(text("ALTER TABLE album_member ADD COLUMN display_name VARCHAR(120)"))
            db.session.commit()
    if "album" in inspector.get_table_names():
        columns = {column["name"] for column in inspector.get_columns("album")}
        if "google_drive_url" not in columns:
            db.session.execute(text("ALTER TABLE album ADD COLUMN google_drive_url VARCHAR(500) NOT NULL DEFAULT ''"))
            db.session.commit()
        if "drive_metadata_file_id" not in columns:
            db.session.execute(text("ALTER TABLE album ADD COLUMN drive_metadata_file_id VARCHAR(255)"))
            db.session.commit()
    if "newsletter" in inspector.get_table_names():
        columns = {column["name"] for column in inspector.get_columns("newsletter")}
        if "template_style" not in columns:
            db.session.execute(text("ALTER TABLE newsletter ADD COLUMN template_style VARCHAR(40) DEFAULT 'gazette'"))
            db.session.commit()


app = create_app()
