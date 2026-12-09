"""Register the two ClickUp webhooks once and print their secrets.

    python -m scripts.register_clickup_webhooks https://<service>.onrender.com

Secrets are saved to ops.secret (never printed). Environment variables
CLICKUP_WEBHOOK_SECRET / CLICKUP_CONTRACTS_WEBHOOK_SECRET, if set, take precedence.
"""
from __future__ import annotations

import sys

from integration.clients.clickup import ClickUpClient
from integration import secrets
from integration.config import settings


def main(base_url: str) -> None:
    cu = ClickUpClient()
    base_url = base_url.rstrip("/")
    existing = {w.get("endpoint") for w in cu.webhooks()}

    def exists(endpoint: str) -> bool:
        if endpoint in existing:
            print(f"skip: webhook for {endpoint} already registered (its secret is already stored)")
            return True
        return False

    if settings.clickup_execution_space_id and not exists(f"{base_url}/clickup/webhook"):
        r = cu.register_webhook(f"{base_url}/clickup/webhook", ["taskStatusUpdated", "taskDeleted"],
                                space_id=settings.clickup_execution_space_id)
        secrets.put("clickup_webhook_secret", r["webhook"]["secret"])
        print("OK: F4 webhook registered, secret saved to the database (ops.secret)")
    elif not settings.clickup_execution_space_id:
        print("skip F4 webhook: CLICKUP_EXECUTION_SPACE_ID is empty")

    if settings.clickup_contracts_list_id and not exists(f"{base_url}/clickup/contracts"):
        r = cu.register_webhook(f"{base_url}/clickup/contracts",
                                ["taskCreated", "taskUpdated", "taskStatusUpdated"],
                                list_id=settings.clickup_contracts_list_id)
        secrets.put("clickup_contracts_webhook_secret", r["webhook"]["secret"])
        print("OK: F7 webhook registered, secret saved to the database (ops.secret)")
    elif not settings.clickup_contracts_list_id:
        print("skip F7 webhook: CLICKUP_CONTRACTS_LIST_ID is empty")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
