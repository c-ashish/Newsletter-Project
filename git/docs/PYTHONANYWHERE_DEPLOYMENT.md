# PythonAnywhere Deployment Guide

This guide deploys the current Flask app to PythonAnywhere.

Life Lately can run on the free PythonAnywhere plan for a small friends group. It uses SQLite by default. Google Drive upload is available when Google credentials are configured and outbound Google API access works on the host.

## 1. Create Account

Create a free account at:

```text
https://www.pythonanywhere.com/
```

Your app URL will look like:

```text
https://YOUR_USERNAME.pythonanywhere.com
```

## 2. Upload Code

Recommended: push this project to GitHub, then clone it from a PythonAnywhere Bash console.

```bash
cd ~
git clone https://github.com/YOUR_GITHUB_USERNAME/YOUR_REPO_NAME.git friends-newsletter
cd friends-newsletter
```

If you do not want to use GitHub yet, use the PythonAnywhere Files tab to upload the project folder.

## 3. Create Virtual Environment

In a PythonAnywhere Bash console:

```bash
cd ~/friends-newsletter
mkvirtualenv --python=/usr/bin/python3.11 friends-newsletter-env
pip install -r requirements.txt
```

If Python 3.11 is unavailable in your PythonAnywhere account, use the closest available Python 3 version and choose the same version when creating the web app.

## 4. Create Production `.env`

Copy the PythonAnywhere env example:

```bash
cp .env.pythonanywhere.example .env
```

Edit `.env` and replace `YOUR_USERNAME`.

Generate a secret key:

```bash
python - <<'PY'
import secrets
print(secrets.token_hex(32))
PY
```

Paste that into `SECRET_KEY`.

For quick local-style testing, keep:

```text
USE_LOCAL_GOOGLE_FALLBACK=true
```

To upload photos to Google Drive, add your Google credential files, set `USE_LOCAL_GOOGLE_FALLBACK=false`, and test album creation plus upload from the hosted app.

## 5. Initialize Database

```bash
mkdir -p instance static/uploads
flask --app app.py init-db
python scripts/seed.py
```

Seed users:

```text
disha@example.com / password123
maya@example.com / password123
```

For real use, create your own account in the app and remove or ignore the seed users.

## 6. Create Web App

In PythonAnywhere:

1. Go to the **Web** tab.
2. Click **Add a new web app**.
3. Choose **Manual configuration**.
4. Choose the same Python version used for the virtualenv.
5. In **Virtualenv**, enter:

```text
/home/YOUR_USERNAME/.virtualenvs/friends-newsletter-env
```

## 7. Configure WSGI File

In the Web tab, open the WSGI configuration file link.

Replace its Flask section with the contents of:

```text
deployment/pythonanywhere_wsgi.py
```

Then change:

```python
USERNAME = "YOUR_USERNAME"
PROJECT_DIR = f"/home/{USERNAME}/friends-newsletter"
```

Use your real PythonAnywhere username.

PythonAnywhere imports your Flask app from the WSGI file. Do not use `flask run` or `app.run()` on PythonAnywhere.

## 8. Static Files Mapping

In the Web tab, add this static files mapping:

```text
URL:       /static/
Directory: /home/YOUR_USERNAME/friends-newsletter/static
```

Click **Reload** after adding it.

## 9. Reload And Test

Click **Reload** in the Web tab.

Open:

```text
https://YOUR_USERNAME.pythonanywhere.com
```

If something fails:

- Check the **Error log** in the Web tab.
- Check the **Server log** in the Web tab.
- Confirm the virtualenv path is correct.
- Confirm `.env` has absolute paths with your username.
- Confirm `/static/` maps to the `static` folder.

## Free Plan Notes

PythonAnywhere free accounts support one web app at `YOUR_USERNAME.pythonanywhere.com`.

Free accounts have restricted outbound internet access. PythonAnywhere's allowlist includes Google domains such as `googleapis.com`, but production OAuth behavior should still be tested carefully before relying on Google Drive/Gmail integrations.

If `USE_LOCAL_GOOGLE_FALLBACK=true`, the app does not make outbound Google Drive upload calls.

## Storage On PythonAnywhere

SQLite database:

```text
/home/YOUR_USERNAME/friends-newsletter/instance/newsletter.db
```

Uploaded photos:

```text
/home/YOUR_USERNAME/friends-newsletter/static/uploads
```

## Production Upgrade Notes

Before using this heavily:

- Replace seed users.
- Use a strong secret key.
- Back up the SQLite database.
- Move to real Gmail sending.
- Consider a paid host or database if usage grows.
