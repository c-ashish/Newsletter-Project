import os
from pathlib import Path

from dotenv import load_dotenv
from google_auth_oauthlib.flow import InstalledAppFlow


SCOPES = ["https://www.googleapis.com/auth/drive.file"]


def main():
    load_dotenv()
    client_secrets_file = os.getenv("GOOGLE_CLIENT_SECRETS_FILE", "credentials/client_secret.json")
    token_file = Path(os.getenv("GOOGLE_TOKEN_FILE", "credentials/token.json"))

    if not Path(client_secrets_file).exists():
        raise FileNotFoundError(
            f"Could not find {client_secrets_file}. Download your OAuth client JSON from Google Cloud first."
        )

    flow = InstalledAppFlow.from_client_secrets_file(client_secrets_file, SCOPES)
    credentials = flow.run_local_server(port=0)
    token_file.parent.mkdir(parents=True, exist_ok=True)
    token_file.write_text(credentials.to_json(), encoding="utf-8")
    print(f"Google token saved to {token_file}")


if __name__ == "__main__":
    main()
