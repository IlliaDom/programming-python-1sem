from task1 import Money
from task3 import ExpenseBook, load_expenses


class BudgetBook(ExpenseBook):
    def __gt__(self, budget):
        if not isinstance(budget, Money):
            return NotImplemented
        return budget < self.total()


BUDGET = Money(5000)  # впишіть свій місячний бюджет

book = BudgetBook(load_expenses())

print("Витрати:", book.total())
print("Бюджет:", BUDGET)
print("book > бюджет:", book > BUDGET)

if book > BUDGET:
    print("Бюджет перевищено на", book.total() - BUDGET)
else:
    print("Вкладаємось, залишок", BUDGET - book.total())
