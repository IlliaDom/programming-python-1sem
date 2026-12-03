import csv
from pathlib import Path
from datetime import date


class ExpenseBook:
    def __init__(self, expenses=None):
        self.expenses = expenses or []

    def __len__(self):
        return len(self.expenses)

    def __contains__(self, category):
        return any(expense["category"] == category for expense in self.expenses)

    def __iter__(self):
        return iter(self.expenses)

    def __getitem__(self, index):
        return self.expenses[index]

    def __add__(self, other):
        if not isinstance(other, ExpenseBook):
            return NotImplemented
        return ExpenseBook(self.expenses + other.expenses)

    def __str__(self):
        total = sum(float(item["amount"]) for item in self.expenses)
        return (
            f"Кількість витрат: {len(self)}\n"
            f"Загальна сума: {total:.2f} UAH"
        )


def load_expenses():
    expenses = []
    file_path = Path(__file__).parent / "data" / "expenses.csv"

    with open(file_path, "r", encoding="utf-8") as file:
        reader = csv.reader(file, delimiter=";")

        for row in reader:
            if not row or row[0].startswith("#") or len(row) < 4:
                continue

            expenses.append({
                "date": date.fromisoformat(row[0]),
                "category": row[1],
                "amount": row[2],
                "note": row[3]
            })

    return expenses

if __name__ == "__main__":    
    expenses = load_expenses()

    first_half = [item for item in expenses if item["date"].day <= 15]
    second_half = [item for item in expenses if item["date"].day > 15]

    book1 = ExpenseBook(first_half)
    book2 = ExpenseBook(second_half)

    print("Перша половина місяця:")
    print(book1)

    print("\nДруга половина місяця:")
    print(book2)

    book = book1 + book2

    print("\nОб'єднана книга витрат:")
    print(book)

    print("\nКількість записів:", len(book))
    print("Чи є категорія transfer:", "transfer" in book)

    print("\nПерша витрата:")
    print(book[0])

    print("\nПеребір витрат:")
    for expense in book:
        print(expense["date"], expense["category"], expense["amount"])
