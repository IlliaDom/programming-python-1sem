from task3 import Expense, RecurringExpense, SharedExpense


class YearlyExpense(Expense):
    def monthly_cost(self):
        return self.amount / 12


expenses = [
    RecurringExpense("2026-10-20", "Транспорт", 100, 20),
    RecurringExpense("2026-10-22", "Мобільний зв'язок", 250, 1),
    SharedExpense("2026-10-25", "Оренда", 6000, 3),
    SharedExpense("2026-10-26", "Комунальні послуги", 1200, 3),
    YearlyExpense("2026-01-01", "Річна підписка", 1200)
]

total = 0

for expense in expenses:
    cost = expense.monthly_cost()
    total += cost
    print(f"{expense.category}: {cost:.2f} грн")

print(f"\nЗагальна місячна вартість: {total:.2f} грн")
