"""One-off (approved by Ana 2026-12-10): update project-plan tasks after the integration work.

Closes the finished tasks with a comment, and only comments on partially finished ones.
"""
from integration.clients.clickup import ClickUpClient

CLOSED = "დახურული"

CLOSE = {
    "z941abxdb9": "შესრულდა: INT_ ველები შექმნილია Deals, Products და Accounts მოდულებში, "
                  "სექცია „INT — ინტეგრაცია (არ შეცვალოთ ხელით)“.",
    "z941abxdbb": "შესრულდა: შექმნილია Space „ერთიანი სისტემა“ — ფოლდერი „გაყიდვების შესრულება“ "
                  "(ხელშეკრულებები, ტექნიკის მომზადება, გადაცემა, After-sales), კონტრაქტების რეგისტრაცია, "
                  "გადაზიდვები, შესყიდვის მოთხოვნები, ინტეგრაციის ინციდენტები, კალენდრები და დეშბორდი „მიმოხილვა“.",
    "z941abxdbp": "შესრულდა: Self Client შექმნილია, refresh token შენახულია სერვერზე "
                  "(scopes: modules.ALL, settings.fields.READ, coql.READ, users.READ).",
    "z941abxdc4": "შესრულდა: INT_ ველები შექმნილია Products და Accounts მოდულებში.",
    "z941abxdc8": "შესრულდა: „გაყიდვების შესრულება“ ფოლდერი Space „ერთიანი სისტემა“-ში, სტატუსებით და "
                  "მორგებული ველებით (Zoho Deal ID, Zoho Deal URL, Template).",
    "z941abxdce": "შესრულდა: Deals INT_ ველები + Workflow Rule „INT_Stage_To_Middleware“ "
                  "(Contracting / Closed Deal → ფუნქცია INT_notify_middleware).",
    "z941abxdcf": "მიღების ტესტი გავლილია TEST გარიგებაზე: Contracting → ClickUp-ში დავალება იქმნება, "
                  "INT_ ველები ივსება; დავალების სტატუსის ცვლილება → Zoho-ში INT_Execution_Status ახლდება. "
                  "Closed Deal-ზე 3 დავალება იქმნება. შენიშვნა: Blueprint-ით Closed Deal-ზე გადასვლა "
                  "პირველ რეალურ გარიგებაზე გადამოწმდება. სატესტო მონაცემები წაშლილია.",
    "z941abxdcn": "შესრულდა: კონტრაქტების სიის ველები და გადახდის ეტაპები (5% / 15% / 80%) — "
                  "ქვედავალებები, თანხები და ვადები ავტომატურად იქმნება (F7), ტესტი გავლილია.",
    "z941abxddh": "შესრულდა: ტესტირება ჩატარდა TEST ჩანაწერებით (Zoho გარიგება და ClickUp კონტრაქტი), "
                  "შემდეგ წაიშალა.",
}

COMMENT_ONLY = {
    "z941abxdax": "პროგრესი: შაბლონი aftersales_handover (Closed Deal → After-sales სია) მზადაა და "
                  "ტესტირებულია. დარჩა: Power BI რეპორტი „ტექნიკა WIN კოდით“.",
    "z941abxdbq": "პროგრესი: ინტეგრაცია ამჟამად მუშაობს Ana-ს API token-ით. დარჩა: ცალკე სერვისული "
                  "მომხმარებლის შექმნა (სასურველია, ლიცენზიის საკითხი).",
    "z941abxdbz": "პროგრესი: Zoho და ClickUp API — შემოწმებულია და მუშაობს. დარჩა: ბალანსი "
                  "(IT-სგან წვდომის მიღების შემდეგ).",
    "z941abxddd": "პროგრესი: Power BI Desktop-ში აწყობილია 3 გვერდი (გარიგებები, შესრულება, გადახდები), "
                  "მონაცემები სერვერზე ყოველ საათში ახლდება. დარჩა: Power BI ექაუნთი, გამოქვეყნება და "
                  "განრიგით განახლება; ბალანსის გვერდები.",
}


def main() -> None:
    cu = ClickUpClient()
    for tid, text in CLOSE.items():
        cu.comment(tid, text)
        cu.http.put(f"/task/{tid}", json={"status": CLOSED})
        print("closed", tid, cu.get_task(tid)["status"]["status"])
    for tid, text in COMMENT_ONLY.items():
        cu.comment(tid, text)
        print("commented", tid)


if __name__ == "__main__":
    main()
