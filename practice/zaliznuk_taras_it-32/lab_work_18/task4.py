from task3 import load_expenses

NAME = "Ivan Petrenko"
GROUP = "PZ-11"


class ExpenseBook:
    def __init__(self):
        self.expenses = []

    def add(self, expense):
        self.expenses.append(expense)

    def total(self):
        return sum(e.amount for e in self.expenses)

    def by_category(self, category):
        return [e for e in self.expenses if e.category == category]

    def category_total(self, category):
        return sum(e.amount for e in self.by_category(category))

    def top(self, n):
        return sorted(self.expenses, key=lambda e: e.amount, reverse=True)[:n]

    def __len__(self):
        return len(self.expenses)


print(f"{NAME}, {GROUP}")

book = ExpenseBook()
for expense in load_expenses("data/expenses.csv"):
    book.add(expense)

print(f"records: {len(book)}")
print(f"total: {book.total():.2f}")

print("by category:")
for category in sorted({e.category for e in book.expenses}):
    print(f"  {category}: {book.category_total(category):.2f} ({len(book.by_category(category))} items)")

print("top 3:")
for e in book.top(3):
    print(" ", e.describe())
