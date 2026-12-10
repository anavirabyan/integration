"""One-off (approved by Ana 2026-12-10, round 3): close 6.2.5."""
from integration.clients.clickup import ClickUpClient
from scripts.update_plan_tasks2 import closed_status

TID = "z941abxdcr"
TEXT = ("შესრულდა ინტეგრაციის მხრიდან: შეხსენებებს აგზავნის სერვერი (F7) — თითოეული გადახდის "
        "ქვედავალებას აქვს შეხსენების თარიღი და ვადა, ClickUp-ის ცალკე ავტომატიზაცია საჭირო აღარ არის.")


def main() -> None:
    cu = ClickUpClient()
    task = cu.get_task(TID)
    cu.comment(TID, TEXT)
    cu.http.put(f"/task/{TID}", json={"status": closed_status(cu, task)})
    print("closed", TID, cu.get_task(TID)["status"]["type"])


if __name__ == "__main__":
    main()
