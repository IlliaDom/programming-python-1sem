import csv
from datetime import date

from task1 import Money


class Expense:
    def __init__(self, date, category, amount, comment=""):
        self.date = date            # datetime.date
        self.category = category
        self.amount = amount        # Money
        self.comment = comment

    def __repr__(self):
        return f"Expense({self.date.isoformat()}, {self.category!r}, {self.amount})"


class ExpenseBook:
    def __init__(self, expenses=None):
        self._expenses = list(expenses) if expenses else []

    def add(self, expense):
        self._expenses.append(expense)

    def total(self):
        return sum((e.amount for e in self._expenses), Money(0))

    def __len__(self):
        return len(self._expenses)

    def __contains__(self, category):
        return any(e.category == category for e in self._expenses)

    def __iter__(self):
        return iter(self._expenses)

    def __getitem__(self, index):
        return self._expenses[index]

    def __add__(self, other):
        if not isinstance(other, ExpenseBook):
            return NotImplemented
        return ExpenseBook(self._expenses + other._expenses)

    def __str__(self):
        return f"{len(self)} expenses, total {self.total()}"

    # порівняння книги з бюджетом (завдання 4)
    def __gt__(self, budget):
        if not isinstance(budget, Money):
            return NotImplemented
        return self.total() > budget

    def __lt__(self, budget):
        if not isinstance(budget, Money):
            return NotImplemented
        return self.total() < budget

    def __ge__(self, budget):
        if not isinstance(budget, Money):
            return NotImplemented
        return self.total() >= budget

    def __le__(self, budget):
        if not isinstance(budget, Money):
            return NotImplemented
        return self.total() <= budget


def load_expenses(path):
    expenses = []
    with open(path, encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            expenses.append(Expense(
                date.fromisoformat(row["date"]),
                row["category"],
                Money(float(row["amount"])),
                row["comment"],
            ))
    return expenses


if __name__ == "__main__":
    NAME = "Ivan Petrenko"
    GROUP = "PZ-11"
    print(f"{NAME}, {GROUP}")

    all_expenses = load_expenses("data/expenses.csv")
    first = ExpenseBook(e for e in all_expenses if e.date.day <= 15)
    second = ExpenseBook(e for e in all_expenses if e.date.day > 15)

    print("first half: ", first)
    print("second half:", second)

    book = first + second
    print("merged:     ", book)
    print("len check:", len(book) == len(first) + len(second))
    print("'food' in book:", "food" in book)
    print("'travel' in book:", "travel" in book)
    print("book[0]:", book[0])
    print("categories:", sorted({e.category for e in book}))
