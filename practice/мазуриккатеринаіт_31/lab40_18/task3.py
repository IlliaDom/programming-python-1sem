# Завдання 3. Клас Expense
import csv
import datetime
from decimal import Decimal, InvalidOperation
from pathlib import Path

EXPENSES_PATH = Path(__file__).resolve().parent / "data" / "expenses.csv"
LIMIT = Decimal("150.00")


class Expense:
    def __init__(self, date, category, amount, comment):
        self.date = datetime.date.fromisoformat(date) if isinstance(date, str) else date
        self.category = category
        self.amount = Decimal(str(amount))
        if not self.amount.is_finite():
            raise ValueError("сума має бути скінченним числом")
        self.comment = comment

    def is_big(self, limit):
        return self.amount > Decimal(str(limit))

    def describe(self):
        return f"{self.date:%d.%m.%Y} {self.category} {self.amount:.2f} ({self.comment})"


def load_expenses(path=EXPENSES_PATH):
    expenses = []
    headers = {"date;category;amount;note", "date;category;amount;comment"}
    with path.open(encoding="utf-8-sig", newline="") as file:
        for number, line in enumerate(file, start=1):
            line = line.strip()
            if not line or line.startswith("#") or (not expenses and line.lower() in headers):
                continue
            try:
                fields = next(csv.reader([line], delimiter=";", strict=True))
                date, category, amount, comment = (field.strip() for field in fields)
                expenses.append(Expense(date, category, amount, comment))
            except (ValueError, InvalidOperation, csv.Error) as error:
                raise ValueError(f"{path.name}, рядок {number}: {error}") from error
    return expenses


def main():
    expenses = load_expenses()
    large_expenses = [expense for expense in expenses if expense.is_big(LIMIT)]
    print(f"Записів витрат: {len(expenses)}")
    print(f"Витрат понад {LIMIT:.2f} грн: {len(large_expenses)}")
    for expense in large_expenses:
        print(expense.describe())


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError) as error:
        raise SystemExit(f"Помилка: {error}")
