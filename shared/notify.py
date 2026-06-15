"""
Email notification utility using Microsoft Graph API (Outlook).
Used by all agents to send digests, alerts, and error reports to Ben.
"""

import requests
from shared.config import OUTLOOK_CLIENT_ID, OUTLOOK_CLIENT_SECRET, OUTLOOK_TENANT_ID, NOTIFICATION_EMAIL
from shared.logger import get_logger

log = get_logger("notify")


def _get_access_token() -> str:
    """Get OAuth2 token for Microsoft Graph API."""
    url = f"https://login.microsoftonline.com/{OUTLOOK_TENANT_ID()}/oauth2/v2.0/token"
    data = {
        "grant_type": "client_credentials",
        "client_id": OUTLOOK_CLIENT_ID(),
        "client_secret": OUTLOOK_CLIENT_SECRET(),
        "scope": "https://graph.microsoft.com/.default",
    }
    resp = requests.post(url, data=data, timeout=10)
    resp.raise_for_status()
    return resp.json()["access_token"]


def send_email(subject: str, body_html: str, to: str = None) -> bool:
    """
    Send an email via Outlook / Microsoft Graph.
    Returns True on success, False on failure (never raises — agents must not crash on email failure).
    """
    recipient = to or NOTIFICATION_EMAIL()
    try:
        token = _get_access_token()
        url = f"https://graph.microsoft.com/v1.0/users/{recipient}/sendMail"
        headers = {"Authorization": f"Bearer {token}", "Content-Type": "application/json"}
        payload = {
            "message": {
                "subject": subject,
                "body": {"contentType": "HTML", "content": body_html},
                "toRecipients": [{"emailAddress": {"address": recipient}}],
            }
        }
        resp = requests.post(url, json=payload, headers=headers, timeout=15)
        resp.raise_for_status()
        log.info(f"Email sent: '{subject}' → {recipient}")
        return True
    except Exception as e:
        log.error(f"Email FAILED: '{subject}' — {e}")
        return False
