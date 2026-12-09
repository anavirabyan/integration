"""Secrets that may live either in Environment or in ops.secret.

Some credentials are produced at runtime (Zoho refresh token from a grant code,
ClickUp webhook secrets from registration). The Render web shell in the desktop
app cannot copy/paste, so scripts store them in ops.secret instead of printing
them. Environment always wins when set.
"""
from __future__ import annotations

import time

_cache: dict[str, tuple[float, str]] = {}
TTL = 300  # seconds


def get(name: str, env_value: str = "") -> str:
    if env_value:
        return env_value
    hit = _cache.get(name)
    if hit and time.time() - hit[0] < TTL:
        return hit[1]
    from . import db

    row = db.fetch_one("SELECT value FROM ops.secret WHERE name = %s", (name,))
    value = row["value"] if row else ""
    _cache[name] = (time.time(), value)
    return value


def put(name: str, value: str) -> None:
    from . import db

    db.execute(
        "INSERT INTO ops.secret (name, value) VALUES (%s, %s) "
        "ON CONFLICT (name) DO UPDATE SET value = EXCLUDED.value, updated_at = now()",
        (name, value),
    )
    _cache.pop(name, None)
