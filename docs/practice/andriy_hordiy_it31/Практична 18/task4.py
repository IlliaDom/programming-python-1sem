from pathlib import Path
path = Path(__file__).resolve().parent / "data" / "expenses.csv"
with open(path, "r", encoding="utf-8") as f:
    expenses_reader = f.readlines()[1:]
class Expense:
    def __init__(self, date, category, amount, comment):
        self.date = date
        self.category = category
        self.amount = float(amount)
        self.comment = comment.strip()
    def is_big(self, limit):
        return self.amount > limit
    def describe(self, limit):
        if self.is_big(limit):
            return f"{self.date}, {self.category}, {self.amount:.2f}, ({self.comment})"
        return f"{self.date}, {self.category}, {self.amount:.2f}, ({self.comment})"


class ExpenseBook:
    def __init__(self):
        self.expenses = []
    def add(self, expense):
        self.expenses.append(expense)
    def total(self):
        return sum(expense.amount for expense in self.expenses)
    def by_category(self, category):
        return [
            expense for expense in self.expenses
            if expense.category == category
        ]
    def top(self, n):
        return sorted(
            self.expenses,
            key=lambda expense: expense.amount,
            reverse=True
        )[:n]

expenses_objects = []
for expense in expenses_reader:
    date, category, amount, comment = expense.strip().split("|")
    expenses_objects.append(Expense(date, category, amount, comment))
book = ExpenseBook()
for expense in expenses_objects:
    book.add(expense)
print("Загальна сума витрат:", book.total())
print("\nВитрати за категорією Food:")
for expense in book.by_category("Food"):
    print(expense.describe(0))
print("\nТри найбільші витрати:")
for expense in book.top(3):
    print(expense.describe(0))
