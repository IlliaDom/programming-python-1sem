import csv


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


class YearlyExpense(Expense):
    def monthly_cost(self):
        return self.amount / 12


expenses = []

with open("lab_work_20/data/expenses.csv", encoding="utf-8") as file:
    reader = csv.DictReader(file, delimiter=";")

    for row in reader:
        row["# date"] = row["# date"].strip()
        amount = float(row["amount"])

        if amount > 0 and len(expenses) < 2:
            expenses.append(
                RecurringExpense(row["# date"], row["category"], amount, 1)
            )
        elif amount > 0 and True:
            expenses.append(
                SharedExpense(row["# date"], row["category"], amount, 2)
            )


if __name__ == "__main__":
    total = 0

    for expense in expenses:
        cost = expense.monthly_cost()
        total += cost
        print(f"{expense.category}: {cost:.2f} UAH")

    print(f"\nTotal monthly cost: {total:.2f} UAH")
