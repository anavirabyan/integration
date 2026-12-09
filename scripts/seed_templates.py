"""Load db/seed_task_templates.sql into ops.task_template (safe to re-run).

    python -m scripts.seed_templates
"""
from __future__ import annotations

from pathlib import Path

from integration import db

SQL = Path(__file__).resolve().parent.parent / "db" / "seed_task_templates.sql"


def main() -> None:
    sql = SQL.read_text(encoding="utf-8")
    if "<LIST_ID>" in sql:
        raise SystemExit("seed file still has <LIST_ID> placeholders")
    db.execute(sql)
    for r in db.fetch_all("SELECT template_key, trigger_stage, clickup_list, due_days FROM ops.task_template "
                          "ORDER BY trigger_stage, due_days"):
        print(f"{r['template_key']:<22} {r['trigger_stage']:<12} list={r['clickup_list']} due+{r['due_days']}d")


if __name__ == "__main__":
    main()
