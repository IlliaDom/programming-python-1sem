class Expense:
    def __init__(self, date, category, amount):
        self.date = date
        self.category = category
        self.amount = amount

    def monthly_cost(self):
        return self.amount


class RecurringExpense(Expense):
    def __init__(self, date, category, amount, times_per_month):
        super().__init__(date, category, amount)
        self.times_per_month = times_per_month

    def monthly_cost(self):
        return self.amount * self.times_per_month


class SharedExpense(Expense):
    def __init__(self, date, category, amount, people):
        super().__init__(date, category, amount)
        self.people = people

    def monthly_cost(self):
        return self.amount / self.people


if __name__ == "__main__":
    expenses = [
        RecurringExpense("2026-10-21", "Транспорт", 100, 2),
        RecurringExpense("2026-10-22", "Мобільний зв'язок", 250, 1),
        SharedExpense("2026-10-20", "Продукти", 500, 2),
        SharedExpense("2026-10-28", "Побутові товари", 300, 2)
    ]

    total = 0

    for expense in expenses:
        cost = expense.monthly_cost()
        total += cost
        print(f"{expense.category}: {cost:.2f} грн")

    print(f"\nЗагальна місячна вартість: {total:.2f} грн")
