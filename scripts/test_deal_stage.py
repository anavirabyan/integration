"""Move the TEST deal to a stage (with Zoho workflows on) and show what F3 did.

Usage: python -m scripts.test_deal_stage <deal_id> <stage>
Refuses any deal whose name does not start with "TEST".
"""
import sys
import time

from integration import db
from integration.clients.zoho import ZohoClient


def main() -> None:
    deal_id, stage = sys.argv[1], " ".join(sys.argv[2:])
    z = ZohoClient()
    deal = z.get_deal(deal_id)
    if not str(deal.get("Deal_Name", "")).startswith("TEST"):
        sys.exit(f"refusing: deal {deal_id} is not a TEST deal")
    resp = z.http.put("/Deals", json={"data": [{"id": deal_id, "Stage": stage}],
                                      "trigger": ["workflow"]})
    print("zoho:", resp["data"][0]["status"])
    time.sleep(15)
    for r in db.fetch_all("select event_key, attempts, last_error, processed_at from ops.inbound_event "
                          "where source='zoho' order by received_at desc limit 3"):
        print("event:", dict(r))
    for r in db.fetch_all("select flow, status, error from ops.sync_log where flow='F3' order by id desc limit 3"):
        print("log:", dict(r))
    d = z.get_deal(deal_id)
    print("INT_ClickUp_Task_IDs:", d.get("INT_ClickUp_Task_IDs"))
    print("INT_Execution_Status:", d.get("INT_Execution_Status"))


if __name__ == "__main__":
    main()
