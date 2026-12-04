# Завдання 2. Сортування та сума власних витрат
import csv
from datetime import date
from pathlib import Path

from task1 import Money

CSV_PATH = Path(__file__).resolve().parent / "data" / "expenses.csv"


def load_expenses():
    records = []
    headers = {"date;category;amount;note", "date;category;amount;comment"}
    with CSV_PATH.open(encoding="utf-8-sig", newline="") as file:
        for line in file:
            line = line.strip()
            if not line or line.startswith("#") or line.lower() in headers:
                continue
            when, category, amount, comment = next(csv.reader([line], delimiter=";", strict=True))
            records.append({"date": date.fromisoformat(when), "category": category,
                            "amount": Money(amount), "comment": comment})
    return records


def main():
    print("Bohdana Tsykhovych, IT-32")
    items = [record["amount"] for record in load_expenses()]
    print("Відсортовані суми:")
    for item in sorted(items):
        print(item)
    print("Разом:", sum(items, Money(0)))
    print("Другий аргумент sum задає початковий Money замість числа 0.")
    try:
        print(Money(10) + 5)
    except TypeError as error:
        print(f"TypeError: {error}")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, csv.Error) as error:
        raise SystemExit(f"Помилка: {error}")
