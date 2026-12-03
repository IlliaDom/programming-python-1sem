from task3 import ExpenseBook, load_expenses
from task1 import Money


class BudgetExpenseBook(ExpenseBook):
    def total(self):
        return Money(sum(
            round(float(expense["amount"]) * 100)
            for expense in self.expenses
        ) / 100)

    def __gt__(self, budget):
        if not isinstance(budget, Money):
            return NotImplemented
        return self.total() > budget


expenses = load_expenses()
book = BudgetExpenseBook(expenses)

budget = Money(500)

print("Загальна сума витрат:", book.total())
print("Місячний бюджет:", budget)

if book > budget:
    print("Бюджет перевищено!")
else:
    print("Витрати в межах бюджету.")
