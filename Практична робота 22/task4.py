from task1 import Money
from task2 import load_expenses
from task3 import ExpenseBook

BUDGET = Money(15000)   
book = ExpenseBook(load_expenses())
print("Витрати:", book.total(), "| Бюджет:", BUDGET)

if book > BUDGET:
    print(f"Перевищення бюджету на {book.total() - BUDGET}")
else:
    print(f"Вкладаюсь, залишок {BUDGET - book.total()}")