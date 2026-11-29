# Завдання 3. Налаштування програми у settings.json
import json
import math
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent
SETTINGS_PATH = BASE / "settings.json"
EXPENSES_PATH = BASE / "data" / "expenses.json"

DEFAULT_SETTINGS = {
    "owner": "Bohdana Tsykhovych",
    "group": "IT-32",
    "currency": "UAH",
    "monthly_limit": 6000,
    "categories": ["coffee", "food", "cafe", "transport", "shopping"],
}


def main():
    print("Bohdana Tsykhovych, IT-32", flush=True)
    try:
        with SETTINGS_PATH.open(encoding="utf-8") as file:
            settings = json.load(file)
    except FileNotFoundError:
        with SETTINGS_PATH.open("x", encoding="utf-8", newline="\n") as file:
            json.dump(DEFAULT_SETTINGS, file, indent=2, ensure_ascii=False)
            file.write("\n")
        print("settings.json not found, default created")
        return
    except json.JSONDecodeError as error:
        sys.exit(f"settings.json: помилка JSON у рядку {error.lineno}: {error.msg}")

    with EXPENSES_PATH.open(encoding="utf-8") as file:
        expenses = json.load(file)

    limit = settings["monthly_limit"]
    currency = settings["currency"]
    spent = math.fsum(item["amount"] for item in expenses)
    categories = ", ".join(settings["categories"])
    print(f"owner: {settings['owner']}, group: {settings['group']}")
    print(f"categories: {categories}")
    print(f"limit: {limit:.2f} {currency}, spent: {spent:.2f} {currency}, "
          f"left: {limit - spent:.2f} {currency}")


if __name__ == "__main__":
    try:
        main()
    except (OSError, json.JSONDecodeError, KeyError, TypeError, ValueError) as error:
        sys.exit(f"Помилка: {error}")
