"""One-off (approved by Ana 2026-12-10, round 2): Power BI tasks.

Closes tasks using their own list's "closed" status, and comments.
"""
from integration.clients.clickup import ClickUpClient

CLOSE = {
    "z941abxdda": "შესრულდა: Gateway არ დასჭირდა — Power BI Service პირდაპირ უკავშირდება ბაზას "
                  "(Render PostgreSQL, მომხმარებელი pbi_reader, მხოლოდ წაკითხვა). ხელით განახლება "
                  "წარმატებით გაიარა 10.12.2026, 05:11.",
    "z941abu8he": "შესრულდა: შექმნილია Power BI ექაუნთი management@autotechno.ge (Microsoft Fabric free). "
                  "რეპორტი Autotechno_Report გამოქვეყნებულია My workspace-ში. გაზიარებისთვის საჭიროა Pro ლიცენზია.",
}

COMMENT_ONLY = {
    "z941abxddd": "პროგრესი: რეპორტი გამოქვეყნებულია Power BI Service-ში (My workspace → Autotechno_Report), "
                  "განრიგით განახლება ჩართულია ყოველდღე 9:00, 12:00, 15:00, 18:00 (თბილისის დრო). "
                  "დარჩა: ბალანსის გვერდები და ხელმძღვანელობისთვის გაზიარება (Pro ლიცენზია).",
}


def closed_status(cu: ClickUpClient, task: dict) -> str:
    lst = cu.http.get(f"/list/{task['list']['id']}")
    for s in lst.get("statuses") or []:
        if s.get("type") == "closed":
            return s["status"]
    raise RuntimeError(f"no closed status in list {task['list']['id']}")


def main() -> None:
    cu = ClickUpClient()
    for tid, text in CLOSE.items():
        task = cu.get_task(tid)
        cu.comment(tid, text)
        cu.http.put(f"/task/{tid}", json={"status": closed_status(cu, task)})
        print("closed", tid, cu.get_task(tid)["status"]["status"])
    for tid, text in COMMENT_ONLY.items():
        cu.comment(tid, text)
        print("commented", tid)


if __name__ == "__main__":
    main()
