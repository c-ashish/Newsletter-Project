import os
from email.mime.text import MIMEText


class GmailService:
    def __init__(self):
        self.use_local = os.getenv("USE_LOCAL_GOOGLE_FALLBACK", "true").lower() == "true"
        self.sender = os.getenv("GMAIL_SENDER_EMAIL", "newsletter@example.com")

    def send_newsletter(self, recipients, subject, html_body):
        if self.use_local:
            return {
                "status": "sent-local",
                "message_id": "local-preview",
                "detail": f"Local fallback logged email to {', '.join(recipients)}",
            }

        message = MIMEText(html_body, "html")
        message["to"] = ", ".join(recipients)
        message["from"] = self.sender
        message["subject"] = subject

        # TODO: Build Gmail API service with OAuth token and call users().messages().send().
        raise NotImplementedError("Configure Gmail API credentials or enable USE_LOCAL_GOOGLE_FALLBACK=true.")
