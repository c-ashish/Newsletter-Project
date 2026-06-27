import os
from pathlib import Path
from uuid import uuid4

from werkzeug.utils import secure_filename


class DriveService:
    def __init__(self):
        self.use_local = os.getenv("USE_LOCAL_GOOGLE_FALLBACK", "true").lower() == "true"
        self.root = Path(os.getenv("LOCAL_STORAGE_ROOT", "static/uploads"))

    def create_album_folder(self, album_name):
        safe = secure_filename(album_name) or "album"
        folder_id = f"local_album_{safe}_{uuid4().hex[:8]}"
        (self.root / folder_id).mkdir(parents=True, exist_ok=True)
        return folder_id

    def create_month_folder(self, album_folder_id, year, month):
        folder_name = f"{year}_{month:02d}"
        folder_id = f"{album_folder_id}/{folder_name}"
        (self.root / folder_id).mkdir(parents=True, exist_ok=True)
        return folder_id

    def create_user_folder(self, month_folder_id, user_name_or_email):
        safe = secure_filename(user_name_or_email) or "member"
        folder_id = f"{month_folder_id}/{safe}"
        (self.root / folder_id).mkdir(parents=True, exist_ok=True)
        return folder_id

    def upload_photo(self, folder_id, file_storage):
        original = secure_filename(file_storage.filename)
        filename = f"{uuid4().hex}_{original}"
        path = self.root / folder_id / filename
        path.parent.mkdir(parents=True, exist_ok=True)
        file_storage.save(path)
        public_url = "/" + str(path).replace("\\", "/")
        return {"file_id": f"local_file_{uuid4().hex[:12]}", "filename": filename, "public_url": public_url}

    # TODO: Replace local fallback with Google Drive folder/file calls for production.
