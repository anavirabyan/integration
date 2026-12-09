"""Exchange a Zoho Self Client grant code for a refresh token (run once).

    python -m scripts.zoho_refresh_token

Needs ZOHO_CLIENT_ID and ZOHO_CLIENT_SECRET in Environment. The grant code is
typed at a hidden prompt (it is valid for the few minutes chosen in the API
console). Prints the refresh token: put it into Render -> Environment ->
ZOHO_REFRESH_TOKEN. Nothing is stored by this script.
"""
from __future__ import annotations

import getpass
import sys

import requests

from integration.config import settings


def main() -> None:
    if not (settings.zoho_client_id and settings.zoho_client_secret):
        sys.exit("Set ZOHO_CLIENT_ID and ZOHO_CLIENT_SECRET in Environment first.")
    code = getpass.getpass("Grant code (hidden): ").strip()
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
    print("\nZOHO_REFRESH_TOKEN =", token)
    print("Scopes:", data.get("scope", "?"), "| API domain:", data.get("api_domain", "?"))


if __name__ == "__main__":
    main()
