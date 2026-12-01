# Завдання 2. Звіт про витрати з бібліотекою tabulate
import sys
from pathlib import Path

from tabulate import tabulate

print("Tars Zaliznyuk, PZ-11")

DATA_FILE = Path(__file__).resolve().parent / "data" / "expenses.csv"


def read_expenses(path):
    """Return a list of (category, amount); skip comments, blank and bad lines."""
    records = []
    with open(path, encoding="utf-8") as file:
        for number, line in enumerate(file, start=1):
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            parts = line.split(";", 3)
            try:
                if len(parts) < 4:
                    raise ValueError("expected 4 fields")
                records.append((parts[1], float(parts[2])))
            except ValueError as error:
                print(f"warning: line {number} skipped: {error}", file=sys.stderr)
    return records


def main():
    """Group expenses by category and print them as a table."""
    try:
        records = read_expenses(DATA_FILE)
    except FileNotFoundError:
        print("error: data/expenses.csv not found", file=sys.stderr)
        return 1
    if not records:
        print("error: no valid records", file=sys.stderr)
        return 1

    # Категорії в порядку першої появи у файлі
    stats = {}
    for category, amount in records:
        count, total = stats.get(category, (0, 0.0))
        stats[category] = (count + 1, total + amount)

    rows = [[category, count, total] for category, (count, total) in stats.items()]
    rows.append(["TOTAL", len(records), sum(amount for _, amount in records)])
    print(tabulate(rows, headers=["category", "count", "total"],
                   tablefmt="github", floatfmt=".2f"))
    return 0


sys.exit(main())
