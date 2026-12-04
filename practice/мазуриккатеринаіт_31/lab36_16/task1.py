# Завдання 1. Перетворення CSV на JSON
import csv
import json
import math
import sys
from pathlib import Path

DATA = Path(__file__).resolve().parent / "data"


def main():
    print("Bohdana Tsykhovych, IT-32", flush=True)
    csv_path = DATA / "expenses.csv"
    json_path = DATA / "expenses.json"
    headers = {"date;category;amount;note", "date;category;amount;comment"}
    expenses = []

    with csv_path.open(encoding="utf-8-sig", newline="") as file:
        for number, line in enumerate(file, start=1):
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            if not expenses and line.lower() in headers:
                continue
            try:
                date_text, category, amount_text, comment = next(
                    csv.reader([line], delimiter=";", strict=True)
                )
                amount = float(amount_text)
                if not math.isfinite(amount):
                    raise ValueError("сума має бути скінченним числом")
            except (ValueError, csv.Error) as error:
                sys.exit(f"{csv_path.name}, рядок {number}: {error}")
            expenses.append({
                "date": date_text.strip(),
                "category": category.strip(),
                "amount": amount,
                "comment": comment.strip(),
            })

    with json_path.open("w", encoding="utf-8", newline="\n") as file:
        json.dump(expenses, file, indent=2, ensure_ascii=False)
        file.write("\n")

    print(f"records: {len(expenses)}")
    print(f"saved: data/expenses.json ({json_path.stat().st_size} bytes)")


if __name__ == "__main__":
    try:
        main()
    except OSError as error:
        sys.exit(f"Помилка: {error}")
