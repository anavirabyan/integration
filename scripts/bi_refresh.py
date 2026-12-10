"""One-off BI maintenance (2026-12-10).

1. Remove the F7 test contract's payments from dwh.supplier_payment
   (the ClickUp test task z941ac4peq was deleted; its copies would still show in
   Power BI and in payment reminders).
2. Reload all Zoho deals into dwh.deal (to fill owner names).
"""
from integration import db, deps
from integration.flows import f5_dwh

TEST_CONTRACT = "z941ac4peq"


def main() -> None:
    n = db.execute("delete from dwh.supplier_payment where contract_id = %s", (TEST_CONTRACT,))
    print("test payments removed:", n)
    db.execute("delete from ops.sync_state where source = %s", ("zoho:Deals",))
    print("deals reloaded:", f5_dwh.load_zoho_deals(deps.get()))
    for r in db.fetch_all("select name, stage, owner from dwh.deal order by name"):
        print(dict(r))


if __name__ == "__main__":
    main()
