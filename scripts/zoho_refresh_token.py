"""Exchange a Zoho Self Client grant code for a refresh token (run once).

    python -m scripts.zoho_refresh_token

The grant code is taken from Environment variable ZOHO_GRANT_CODE (paste it in
the Render dashboard, where clipboard paste works) or, if that is empty, from a
hidden prompt. The refresh token is saved to ops.secret in the database and is
never printed, so nobody has to copy it anywhere. ZOHO_REFRESH_TOKEN in
Environment, if set, still takes precedence.

A grant code works once and expires after the minutes chosen in the API console.
"""
from __future__ import annotations

import getpass
import os
import sys

import requests

from integration import db
from integration.config import settings


def main() -> None:
    if not (settings.zoho_client_id and settings.zoho_client_secret):
        sys.exit("Set ZOHO_CLIENT_ID and ZOHO_CLIENT_SECRET in Environment first.")
    code = os.environ.get("ZOHO_GRANT_CODE", "").strip() or getpass.getpass("Grant code (hidden): ").strip()
    if not code:
        sys.exit("No grant code.")
    r = requests.post(settings.zoho_accounts_url, params={
        "grant_type": "authorization_code",
        "client_id": settings.zoho_client_id,
        "client_secret": settings.zoho_client_secret,
        "code": code,
    }, timeout=30)
    data = r.json() if r.content else {}
    token = data.get("refresh_token")
    if not token:
        sys.exit(f"No refresh token: {data.get('error', r.status_code)}. "
                 "The code may be expired or already used - generate a new one.")
    db.execute(
        "INSERT INTO ops.secret (name, value) VALUES ('zoho_refresh_token', %s) "
        "ON CONFLICT (name) DO UPDATE SET value = EXCLUDED.value, updated_at = now()",
        (token,),
    )
    print("OK: Zoho refresh token saved to the database (ops.secret).")
    print("Scopes:", data.get("scope", "?"))
    print("You can now delete ZOHO_GRANT_CODE from Environment (it is single-use anyway).")


if __name__ == "__main__":
    main()
