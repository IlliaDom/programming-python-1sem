import csv


class Expense:
    def __init__(self, date, category, amount, comment):
        self.date = date
        self.category = category
        self.amount = float(amount)
        self.comment = comment

    def is_big(self, limit):
        return self.amount > limit

    def describe(self):
        return (
            f"{self.date} {self.category} "
            f"{self.amount:.2f} ({self.comment})"
        )


expenses = []

with open("data/expenses.csv", "r", encoding="utf-8") as file:
    reader = csv.DictReader(file, delimiter=";", skipinitialspace=True)
    reader.fieldnames = [name.lstrip("# ").strip() for name in reader.fieldnames]

    for row in reader:
        expense = Expense(
            row["date"],
            row["category"],
            row["amount"],
            row["note"]
        )
        expenses.append(expense)


limit = 100

print("Усі витрати:", len(expenses))
print(f"Великі витрати (понад {limit} грн):")

for expense in expenses:
    if expense.is_big(limit):
        print(expense.describe())