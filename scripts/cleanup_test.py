"""One-off: delete the integration test data (approved by Ana 2026-12-10).

Deletes only the listed ClickUp tasks and Zoho deal, and only if their names
contain "TEST". ClickUp tasks go to ClickUp trash; the Zoho deal goes to the
Zoho recycle bin. Matching ops.id_map rows are removed.
"""
from integration import db
from integration.clients.clickup import ClickUpClient
from integration.clients.zoho import ZohoClient

TASKS = ["z941ac4wg2", "z941ac4wg3", "z941ac4wg4", "z941ac4wg5", "z941ac4peq"]
DEAL = "986755000001489001"


def main() -> None:
    cu, z = ClickUpClient(), ZohoClient()
    for tid in TASKS:
        try:
            name = cu.get_task(tid).get("name", "")
        except Exception as exc:  # noqa: BLE001
            print("task", tid, "not found:", exc)
            continue
        if "TEST" not in name:
            print("SKIP (not a TEST task):", tid, name)
            continue
        cu.http.request("DELETE", f"/task/{tid}")
        print("deleted task", tid, name)
    n = db.execute("delete from ops.id_map where clickup_id = any(%s)", (TASKS,))
    print("id_map rows removed (tasks):", n)

    deal = z.get_deal(DEAL)
    if str(deal.get("Deal_Name", "")).startswith("TEST"):
        z.http.request("DELETE", f"/Deals?ids={DEAL}")
        n = db.execute("delete from ops.id_map where zoho_id = %s", (DEAL,))
        print("deleted deal", DEAL, deal.get("Deal_Name"), "| id_map rows:", n)
    else:
        print("SKIP deal (not TEST):", deal.get("Deal_Name"))


if __name__ == "__main__":
    main()
