import csv
import json
import os

NAME = "Ivan Petrenko"
GROUP = "PZ-11"

CSV_PATH = "data/expenses.csv"
JSON_PATH = "data/expenses.json"

print(f"{NAME}, {GROUP}")

records = []
with open(CSV_PATH, encoding="utf-8", newline="") as f:
    for row in csv.DictReader(f):
        records.append({
            "date": row["date"],
            "category": row["category"],
            "amount": float(row["amount"]),
            "comment": row["comment"],
        })

with open(JSON_PATH, "w", encoding="utf-8") as f:
    json.dump(records, f, indent=2, ensure_ascii=False)

print(f"records: {len(records)}")
print(f"saved: {JSON_PATH} ({os.path.getsize(JSON_PATH)} bytes)")
