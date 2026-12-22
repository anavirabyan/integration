"""Read-only: tasks of a list touched in a month (created, closed or updated).

Usage: python -m scripts.month_tasks [YYYY-MM] [list_id] [part]
Prints compact lines: id | status | created | closed | updated | parent | name | description start.
`part` (1, 2, ...) prints 40 tasks per part so the Render shell can show them.
"""
import sys
from datetime import date, datetime, timezone

from integration.clients.clickup import ClickUpClient

DEFAULT_LIST = "901804052928"
PER_PART = 40


def _d(ms):
    if not ms:
        return "-"
    return datetime.fromtimestamp(int(ms) / 1000, tz=timezone.utc).date().isoformat()


def main() -> None:
    month = sys.argv[1] if len(sys.argv) > 1 else "2026-11"
    list_id = sys.argv[2] if len(sys.argv) > 2 else DEFAULT_LIST
    part = int(sys.argv[3]) if len(sys.argv) > 3 else 1
    y, m = (int(x) for x in month.split("-"))
    lo = date(y, m, 1).isoformat()
    hi = date(y + (m == 12), m % 12 + 1, 1).isoformat()
    cu = ClickUpClient()
    names, rows, page = {}, [], 0
    while True:
        data = cu.http.get(f"/list/{list_id}/task", params={
            "page": page, "include_closed": "true", "subtasks": "true"})
        tasks = data.get("tasks") or []
        for t in tasks:
            names[t["id"]] = t.get("name") or ""
            c, d, u = _d(t.get("date_created")), _d(t.get("date_closed") or t.get("date_done")), _d(t.get("date_updated"))
            if any(lo <= x < hi for x in (c, d, u)):
                desc = " ".join((t.get("text_content") or "").split())[:90]
                rows.append((c, t["id"], (t.get("status") or {}).get("status", "?"), c, d, u,
                             t.get("parent") or "", t.get("name") or "", desc))
        if data.get("last_page", True) or not tasks:
            break
        page += 1
    rows.sort()
    chunk = rows[(part - 1) * PER_PART: part * PER_PART]
    for _, tid, st, c, d, u, parent, name, desc in chunk:
        p = names.get(parent, parent)[:25] if parent else ""
        print(f"{tid}|{st}|{c}|{d}|{u}|{p}|{name[:70]}|{desc}")
    print(f"total {len(rows)} in {month}; part {part} of {(len(rows) + PER_PART - 1) // PER_PART}")


if __name__ == "__main__":
    main()
