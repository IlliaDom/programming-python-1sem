from datetime import date


class Expense:
    def __init__(self, date, category, amount):
        self.date = date
        self.category = category
        self.amount = amount

    def monthly_cost(self):
        return self.amount


class RecurringExpense(Expense):
    """Регулярна витрата: сума повторюється times_per_month разів на місяць."""

    def __init__(self, date, category, amount, times_per_month):
        super().__init__(date, category, amount)
        self.times_per_month = times_per_month

    def monthly_cost(self):
        return self.amount * self.times_per_month


class SharedExpense(Expense):
    """Спільна витрата: сума ділиться між people людьми."""

    def __init__(self, date, category, amount, people):
        super().__init__(date, category, amount)
        self.people = people

    def monthly_cost(self):
        return self.amount / self.people


def total_monthly(expenses):
    total = 0
    for e in expenses:
        total += e.monthly_cost()   # без isinstance: кожен обʼєкт рахує сам
    return total


if __name__ == "__main__":
    NAME = "Ivan Petrenko"
    GROUP = "PZ-11"
    print(f"{NAME}, {GROUP}")

    expenses = [
        Expense(date(2026, 11, 3), "fun", 250.00),
        RecurringExpense(date(2026, 11, 1), "transport", 8.00, 40),   # метро
        RecurringExpense(date(2026, 11, 1), "phone", 150.00, 1),      # мобільний звʼязок
        SharedExpense(date(2026, 11, 1), "rent", 9000.00, 3),         # оренда на трьох
        SharedExpense(date(2026, 11, 5), "internet", 300.00, 2),
    ]

    for e in expenses:
        print(f"{type(e).__name__:17} {e.category:10} {e.monthly_cost():9.2f}")
    print(f"total per month: {total_monthly(expenses):.2f}")
