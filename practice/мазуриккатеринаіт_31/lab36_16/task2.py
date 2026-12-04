# Завдання 2. Прочитати, змінити й записати JSON
import json
import sys
from datetime import date
from pathlib import Path

DATA = Path(__file__).resolve().parent / "data"
NEW_EXPENSE = {
    "category": "coffee",
    "amount": 20.00,
    "comment": "Демонстраційний запис для П16",
}


def main():
    print("Bohdana Tsykhovych, IT-32", flush=True)
    with (DATA / "expenses.json").open(encoding="utf-8") as file:
        expenses = json.load(file)

    expenses.append({"date": date.today().isoformat(), **NEW_EXPENSE})
    updated = [record for record in expenses if record["amount"] >= 10]
    removed = len(expenses) - len(updated)

    with (DATA / "expenses_updated.json").open(
        "w", encoding="utf-8", newline="\n"
    ) as file:
        json.dump(updated, file, indent=2, ensure_ascii=False)
        file.write("\n")

    print("added: 1")
    print(f"removed: {removed}")
    print("saved: data/expenses_updated.json")


if __name__ == "__main__":
    try:
        main()
    except (OSError, json.JSONDecodeError) as error:
        sys.exit(f"Помилка: {error}")
