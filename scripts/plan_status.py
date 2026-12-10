"""Read-only: status of the integration project-plan tasks ("1.2.5 · ...") in ClickUp.

Usage: python -m scripts.plan_status [list_id]
Prints one line per plan task: number, status, checklist done/total, name.
"""
import re
import sys

from integration.clients.clickup import ClickUpClient

DEFAULT_LIST = "901804052928"
PLAN = re.compile(r"^\s*(\d+(?:\.\d+)+)\s*[·.\-]")


def main() -> None:
    list_id = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_LIST
    cu = ClickUpClient()
    rows, page = [], 0
    while True:
        data = cu.http.get(f"/list/{list_id}/task", params={
            "page": page, "include_closed": "true", "subtasks": "true"})
        tasks = data.get("tasks") or []
        for t in tasks:
            m = PLAN.match(t.get("name") or "")
            if not m:
                continue
            items = [i for c in t.get("checklists") or [] for i in c.get("items") or []]
            done = sum(1 for i in items if i.get("resolved"))
            rows.append((tuple(int(x) for x in m.group(1).split(".")), m.group(1),
                         (t.get("status") or {}).get("status", "?"), f"{done}/{len(items)}",
                         t["name"][:70], t["id"]))
        if data.get("last_page", True) or not tasks:
            break
        page += 1
    rows.sort()
    for _, num, status, chk, name, tid in rows:
        print(f"{num:7} | {status:22} | {chk:5} | {tid} | {name}")
    print("total:", len(rows))


if __name__ == "__main__":
    main()
