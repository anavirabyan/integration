"""One-off (approved by Ana 2026-12-10, round 4): close tasks Ana confirmed as done."""
from integration.clients.clickup import ClickUpClient
from scripts.update_plan_tasks2 import closed_status

CLOSE = {
    "z941abxdbc": "დახურულია Ana-ს დადასტურებით: ეტაპობრივი დანერგვა დამტკიცებულია.",
    "z941abxdbe": "დახურულია Ana-ს დადასტურებით: ხარჯები დამტკიცებულია.",
    "z941abxdbg": "დახურულია Ana-ს დადასტურებით: წერილი Gegidze Consulting-ს გაეგზავნა.",
    "z941abxdbh": "დახურულია Ana-ს დადასტურებით: Gegidze Consulting-მა წერილს უპასუხა.",
    "z941abxdd0": "დახურულია Ana-ს დადასტურებით: Gegidze Consulting-მა webhook გამოგზავნა ელფოსტით. "
                  "შემდეგი ნაბიჯი: 7.6 — F6-ის მიღების ტესტი.",
}


def main() -> None:
    cu = ClickUpClient()
    for tid, text in CLOSE.items():
        task = cu.get_task(tid)
        cu.comment(tid, text)
        cu.http.put(f"/task/{tid}", json={"status": closed_status(cu, task)})
        print("closed", tid, cu.get_task(tid)["status"]["type"])


if __name__ == "__main__":
    main()
