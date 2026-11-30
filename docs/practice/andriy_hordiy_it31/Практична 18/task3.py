from pathlib import Path

path = Path(__file__).resolve().parent/"data"/"expenses.csv"
with open(path, "r", encoding="utf-8") as f:
    expenses_reader = f.readlines()[1:]

class Expense:
    def __init__(self, date, category, amount, comment):
        self.date = date
        self.category = category
        self.amount = amount
        self.comment = comment
    def is_big(self, limit):
        return self.amount > limit
    def describe(self,limit):
        if self.is_big(limit):
            return f"{self.date}, {self.category}, {self.amount}, ({self.comment})"
print(expenses_reader)
expenses_objects = []
for expense in expenses_reader:
    date, category, amount, comment = expense.split("|")
    expenses_objects.append(Expense(date, category, float(amount), comment))
for expense in expenses_objects:
    result = expense.describe(700)
    if result:
        print(result)
print(expenses_objects) 