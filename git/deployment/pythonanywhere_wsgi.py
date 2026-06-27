"""
PythonAnywhere WSGI template for Life Lately.

Copy this file's contents into the WSGI configuration file linked from the
PythonAnywhere Web tab, then replace YOUR_USERNAME and PROJECT_DIR.
"""

import os
import sys
from pathlib import Path


USERNAME = "YOUR_USERNAME"
PROJECT_DIR = f"/home/{USERNAME}/friends-newsletter"

if PROJECT_DIR not in sys.path:
    sys.path.insert(0, PROJECT_DIR)

env_path = Path(PROJECT_DIR) / ".env"
if env_path.exists():
    for line in env_path.read_text().splitlines():
        line = line.strip()
        if line and not line.startswith("#") and "=" in line:
            key, value = line.split("=", 1)
            os.environ.setdefault(key, value)

os.environ.setdefault("USE_LOCAL_GOOGLE_FALLBACK", "true")
os.environ.setdefault("LOCAL_STORAGE_ROOT", f"{PROJECT_DIR}/static/uploads")
os.environ.setdefault("DATABASE_URL", f"sqlite:///{PROJECT_DIR}/instance/newsletter.db")

from app import app as application  # noqa: E402
