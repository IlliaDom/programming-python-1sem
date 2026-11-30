import csv


class Expense:
    def __init__(self, date, category, amount, comment):
        self.date = date
        self.category = category
        self.amount = float(amount)
        self.comment = comment

    def describe(self):
        return f"{self.date} {self.category} {self.amount:.2f} ({self.comment})"


class ExpenseBook:
    def __init__(self):
        self.expenses = []

    def add(self, expense):
        self.expenses.append(expense)

    def total(self):
        return sum(expense.amount for expense in self.expenses)

    def by_category(self, category):
        return sum(
            expense.amount
            for expense in self.expenses
            if expense.category == category
        )

    def top(self, n):
        return sorted(
            self.expenses,
            key=lambda expense: expense.amount,
            reverse=True
        )[:n]


book = ExpenseBook()

with open("data/expenses.csv", "r", encoding="utf-8") as file:
    reader = csv.DictReader(file, delimiter=";", skipinitialspace=True)
    reader.fieldnames = [
        name.lstrip("# ").strip() for name in reader.fieldnames
    ]

    for row in reader:
        expense = Expense(
            row["date"],
            row["category"],
            row["amount"],
            row["note"]
        )
        book.add(expense)


print("Загальна сума:", book.total(), "грн")

print("\nВитрати за категоріями:")
for category in ["food", "transport", "entertainment"]:
    print(category, ":", book.by_category(category), "грн")

print("\nТоп-3 найбільші витрати:")
for expense in book.top(3):
    print(expense.describe())