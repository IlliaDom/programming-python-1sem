from datetime import date

from task3 import Expense, RecurringExpense, SharedExpense, total_monthly


class YearlyExpense(Expense):
    """Річна витрата (підписка): місячна вартість = сума / 12."""

    def monthly_cost(self):
        return self.amount / 12


NAME = "Ivan Petrenko"
GROUP = "PZ-11"
print(f"{NAME}, {GROUP}")

expenses = [
    Expense(date(2026, 11, 3), "fun", 250.00),
    RecurringExpense(date(2026, 11, 1), "transport", 8.00, 40),
    RecurringExpense(date(2026, 11, 1), "phone", 150.00, 1),
    SharedExpense(date(2026, 11, 1), "rent", 9000.00, 3),
    SharedExpense(date(2026, 11, 5), "internet", 300.00, 2),
]
print(f"total before: {total_monthly(expenses):.2f}")

expenses.append(YearlyExpense(date(2026, 11, 10), "subscription", 2400.00))
print(f"total after:  {total_monthly(expenses):.2f}")
print(f"yearly part:  {expenses[-1].monthly_cost():.2f}")
