# Завдання 4. Клас ExpenseBook
from decimal import Decimal

from task3 import load_expenses


class ExpenseBook:
    def __init__(self):
        self.expenses = []

    def add(self, expense):
        self.expenses.append(expense)

    def total(self):
        return sum((expense.amount for expense in self.expenses), Decimal(0))

    def by_category(self, category):
        return [expense for expense in self.expenses if expense.category == category]

    def top(self, n):
        by_amount = sorted(self.expenses, key=lambda expense: expense.amount, reverse=True)
        return by_amount[:max(0, n)]


def main():
    book = ExpenseBook()
    for expense in load_expenses():
        book.add(expense)

    print(f"Записів витрат: {len(book.expenses)}")
    print(f"Разом: {book.total():.2f} грн")
    print("Суми за категоріями:")
    categories = sorted({expense.category for expense in book.expenses})
    for category in categories:
        amount = sum(expense.amount for expense in book.by_category(category))
        print(f"  {category}: {amount:.2f} грн")

    print("Три найбільші витрати:")
    for expense in book.top(3):
        print(f"  {expense.describe()}")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError) as error:
        raise SystemExit(f"Помилка: {error}")
