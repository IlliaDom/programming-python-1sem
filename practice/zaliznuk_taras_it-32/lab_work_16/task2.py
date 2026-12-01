import json
from datetime import date

NAME = "Ivan Petrenko"
GROUP = "PZ-11"

SRC = "data/expenses.json"
DST = "data/expenses_updated.json"

print(f"{NAME}, {GROUP}")

with open(SRC, encoding="utf-8") as f:
    records = json.load(f)

new_record = {
    "date": date.today().isoformat(),
    "category": "food",
    "amount": 100.0,
    "comment": "Новий запис",
}
records.append(new_record)
added = 1

before = len(records)
records = [r for r in records if r["amount"] >= 10]
removed = before - len(records)

with open(DST, "w", encoding="utf-8") as f:
    json.dump(records, f, indent=2, ensure_ascii=False)

print(f"added: {added}")
print(f"removed: {removed}")
print(f"saved: {DST}")
