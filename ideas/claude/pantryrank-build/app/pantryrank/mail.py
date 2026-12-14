"""Sending email through Postmark. Off until two settings exist:

  POSTMARK_SERVER_TOKEN   the Server API token from Postmark (Server > API Tokens)
  MAIL_FROM               a sender address on a domain you've verified in Postmark, e.g. "PantryRank <hello@yourdomain.co.uk>"

Optional: POSTMARK_STREAM (default "outbound").

With either one missing, enabled() is False, the site hides "forgot password", and send() does nothing.
"""
import os
import httpx

API = "https://api.postmarkapp.com/email"


def enabled():
    return bool(os.environ.get("POSTMARK_SERVER_TOKEN") and os.environ.get("MAIL_FROM"))


def send(to, subject, text, client=None):
    """Send one plain-text email. Returns True on success. Never raises: a failed email must not break a request."""
    if not enabled():
        return False
    body = {"From": os.environ["MAIL_FROM"], "To": to, "Subject": subject, "TextBody": text,
            "MessageStream": os.environ.get("POSTMARK_STREAM", "outbound")}
    headers = {"X-Postmark-Server-Token": os.environ["POSTMARK_SERVER_TOKEN"], "Accept": "application/json",
               "Content-Type": "application/json"}
    try:
        r = (client or httpx).post(API, json=body, headers=headers, timeout=15)
        ok = r.status_code == 200 and r.json().get("ErrorCode", 0) == 0
        if not ok:
            print("mail: Postmark said", r.status_code, r.text[:200], flush=True)
        return ok
    except Exception as ex:
        print("mail: failed", repr(ex), flush=True)
        return False
