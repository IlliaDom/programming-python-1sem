import csv
import json
import os
import sys

NAME = "Ivan Petrenko"
GROUP = "PZ-11"

SETTINGS_PATH = "settings.json"
EXPENSES_PATH = "data/expenses.csv"

DEFAULTS = {
    "owner": NAME,
    "group": GROUP,
    "currency": "UAH",
    "monthly_limit": 6000,
    "categories": ["food", "transport", "fun"],
}

print(f"{NAME}, {GROUP}")

if not os.path.exists(SETTINGS_PATH):
    with open(SETTINGS_PATH, "w", encoding="utf-8") as f:
        json.dump(DEFAULTS, f, indent=2, ensure_ascii=False)
    print("settings.json not found, default created")
    sys.exit(0)

try:
    with open(SETTINGS_PATH, encoding="utf-8") as f:
        settings = json.load(f)
except json.JSONDecodeError as e:
    # Файл НЕ перезаписуємо: у ньому можуть бути дані користувача,
    # які він захоче виправити вручну.
    print(f"settings.json is corrupted: line {e.lineno}, column {e.colno}: {e.msg}",
          file=sys.stderr)
    sys.exit(1)

with open(EXPENSES_PATH, encoding="utf-8", newline="") as f:
    spent = sum(float(row["amount"]) for row in csv.DictReader(f))

limit = settings["monthly_limit"]
cur = settings["currency"]
print(f"limit: {limit:.2f} {cur}, spent: {spent:.2f} {cur}, left: {limit - spent:.2f} {cur}")
