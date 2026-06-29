import os
import re
from io import BytesIO
from pathlib import Path
from uuid import uuid4

from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
from googleapiclient.http import MediaIoBaseUpload
from werkzeug.utils import secure_filename

from services.photo_service import build_jpeg_preview, is_web_displayable, preview_filename


class DriveService:
    SCOPES = ["https://www.googleapis.com/auth/drive.file"]

    def __init__(self):
        self.use_local = os.getenv("USE_LOCAL_GOOGLE_FALLBACK", "true").lower() == "true"
        self.root = Path(os.getenv("LOCAL_STORAGE_ROOT", "static/uploads"))
        self.token_file = os.getenv("GOOGLE_TOKEN_FILE", "credentials/token.json")
        self.make_files_public = os.getenv("GOOGLE_DRIVE_MAKE_FILES_PUBLIC", "true").lower() == "true"
        self._service = None

    @staticmethod
    def extract_folder_id(folder_url):
        if not folder_url:
            return None
        patterns = [
            r"/folders/([a-zA-Z0-9_-]+)",
            r"[?&]id=([a-zA-Z0-9_-]+)",
        ]
        for pattern in patterns:
            match = re.search(pattern, folder_url)
            if match:
                return match.group(1)
        return folder_url.strip()

    @property
    def service(self):
        if self._service is None:
            if not os.path.exists(self.token_file):
                raise RuntimeError(
                    "Google Drive is enabled, but GOOGLE_TOKEN_FILE was not found. "
                    "Create credentials/token.json or set USE_LOCAL_GOOGLE_FALLBACK=true for local testing."
                )
            credentials = Credentials.from_authorized_user_file(self.token_file, self.SCOPES)
            self._service = build("drive", "v3", credentials=credentials)
        return self._service

    def create_album_folder(self, album_name, parent_folder_id=None):
        safe = secure_filename(album_name) or "album"
        if not self.use_local:
            parent_folder_id = parent_folder_id or os.getenv("GOOGLE_DRIVE_ROOT_FOLDER_ID")
            return self._create_drive_folder(safe, parent_folder_id)

        folder_id = f"local_album_{safe}_{uuid4().hex[:8]}"
        (self.root / folder_id).mkdir(parents=True, exist_ok=True)
        return folder_id

    def create_month_folder(self, album_folder_id, year, month):
        folder_name = f"{year}_{month:02d}"
        if not self.use_local:
            return self._create_drive_folder(folder_name, album_folder_id)

        folder_id = f"{album_folder_id}/{folder_name}"
        (self.root / folder_id).mkdir(parents=True, exist_ok=True)
        return folder_id

    def create_user_folder(self, month_folder_id, user_name_or_email):
        safe = secure_filename(user_name_or_email) or "member"
        if not self.use_local:
            return self._create_drive_folder(safe, month_folder_id)

        folder_id = f"{month_folder_id}/{safe}"
        (self.root / folder_id).mkdir(parents=True, exist_ok=True)
        return folder_id

    def upload_photo(self, folder_id, file_storage):
        original = secure_filename(file_storage.filename)
        filename = f"{uuid4().hex}_{original}"
        file_storage.stream.seek(0)
        file_bytes = file_storage.read()
        preview_bytes = None if is_web_displayable(original) else build_jpeg_preview(file_bytes, original)
        display_filename = preview_filename(filename) if preview_bytes else filename

        if not self.use_local:
            file_id = self._upload_drive_file(
                folder_id,
                filename,
                file_bytes,
                file_storage.mimetype or "application/octet-stream",
            )
            display_file_id = file_id
            if preview_bytes:
                display_file_id = self._upload_drive_file(
                    folder_id,
                    display_filename,
                    preview_bytes,
                    "image/jpeg",
                )
            return {
                "file_id": file_id,
                "filename": filename,
                "public_url": f"https://drive.google.com/uc?export=view&id={display_file_id}",
            }

        path = self.root / folder_id / filename
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(file_bytes)
        public_path = path
        if preview_bytes:
            preview_path = path.parent / display_filename
            preview_path.write_bytes(preview_bytes)
            public_path = preview_path
        public_url = "/" + str(public_path).replace("\\", "/")
        return {"file_id": f"local_file_{uuid4().hex[:12]}", "filename": filename, "public_url": public_url}

    def _upload_drive_file(self, folder_id, filename, file_bytes, mimetype):
        media = MediaIoBaseUpload(
            BytesIO(file_bytes),
            mimetype=mimetype,
            resumable=False,
        )
        metadata = {"name": filename, "parents": [folder_id]}
        uploaded = (
            self.service.files()
            .create(body=metadata, media_body=media, fields="id,name,webViewLink")
            .execute()
        )
        file_id = uploaded["id"]
        if self.make_files_public:
            self.service.permissions().create(
                fileId=file_id,
                body={"role": "reader", "type": "anyone"},
                fields="id",
            ).execute()
        return file_id

    def _create_drive_folder(self, folder_name, parent_folder_id=None):
        metadata = {
            "name": folder_name,
            "mimeType": "application/vnd.google-apps.folder",
        }
        if parent_folder_id:
            metadata["parents"] = [parent_folder_id]
        folder = self.service.files().create(body=metadata, fields="id").execute()
        return folder["id"]
