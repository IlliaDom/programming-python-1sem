from task1 import Expense, load_csv

NAME = "Ivan Petrenko"
GROUP = "PZ-11"

print(f"{NAME}, {GROUP}")

expenses = load_csv("data/expenses.csv")
print(f"created: {Expense.count}")

print("--- before")
for e in expenses[:3]:
    print(e.describe())

Expense.set_currency("USD")

print("--- after Expense.set_currency('USD')")
for e in expenses[:3]:
    print(e.describe())
print("class currency:", Expense.currency)
print("instance dict has currency:", "currency" in expenses[0].__dict__)
