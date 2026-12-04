# Завдання 2. Звіт про витрати за категоріями
import csv
import sys
from collections import defaultdict
from decimal import Decimal, InvalidOperation
from pathlib import Path

NAME = "Bohdana Tsykhovych"
GROUP = "IT-32"
EXPENSES = Path(__file__).resolve().parent / "data" / "expenses.csv"


def main():
    print(f"{NAME}, {GROUP}", flush=True)
    from tabulate import tabulate

    categories = defaultdict(list)
    try:
        with EXPENSES.open(encoding="utf-8-sig", newline="") as file:
            for number, line in enumerate(file, start=1):
                if not line.strip() or line.lstrip().startswith("#"):
                    continue
                try:
                    _, category, amount, _ = next(
                        csv.reader([line], delimiter=";", strict=True)
                    )
                    category = category.strip()
                    amount = Decimal(amount)
                    if not category or not amount.is_finite():
                        raise ValueError
                except (ValueError, InvalidOperation, csv.Error):
                    print(f"Попередження: пропущено рядок {number}.", file=sys.stderr)
                    continue
                categories[category].append(amount)
    except OSError as exc:
        sys.exit(f"Не вдалося прочитати {EXPENSES}: {exc}")

    rows = [[category, len(amounts), f"{sum(amounts):.2f}"]
            for category, amounts in categories.items()]
    count = sum(len(amounts) for amounts in categories.values())
    total = sum(amount for amounts in categories.values() for amount in amounts)
    rows.append(["TOTAL", count, f"{total:.2f}"])
    print(tabulate(rows, headers=["category", "count", "total"],
                   tablefmt="github", disable_numparse=[0, 2],
                   colalign=("left", "right", "right")))


if __name__ == "__main__":
    main()
