import csv
from pathlib import Path
from task1 import Money

DATA_FILE = Path(__file__).parent / "data" / "expenses.csv"


def load_expenses():
    expenses = []

    with open(DATA_FILE, "r", encoding="utf-8") as file:
        reader = csv.reader(file, delimiter=";")

        for row in reader:
            if not row or row[0].startswith("#"):
                continue

            if len(row) < 3:
                continue

            amount = float(row[2])
            expenses.append(Money(amount))

    return expenses


expenses = load_expenses()

print("Кількість витрат:", len(expenses))

print("\nВитрати за зростанням:")
for expense in sorted(expenses):
    print(expense)

total = sum(expenses, Money(0))
print("\nЗагальна сума:", total)

print("\nПеревірка Money(10) + 5:")
try:
    print(Money(10) + 5)
except TypeError as error:
    print("Помилка:", error)
