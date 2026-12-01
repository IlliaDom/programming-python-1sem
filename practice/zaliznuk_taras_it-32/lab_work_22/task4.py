from task1 import Money
from task3 import ExpenseBook, load_expenses

NAME = "Ivan Petrenko"
GROUP = "PZ-11"
BUDGET = Money(6000)   # ваш реальний місячний бюджет

print(f"{NAME}, {GROUP}")

book = ExpenseBook(load_expenses("data/expenses.csv"))
print("total: ", book.total())
print("budget:", BUDGET)
print(f"book > {BUDGET}:", book > BUDGET)

if book > BUDGET:
    print("over budget by", book.total() - BUDGET)
else:
    print("within budget, left", BUDGET - book.total())

print("book > Money(1000):", book > Money(1000))
