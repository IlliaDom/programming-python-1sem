import csv

NAME = "Ivan Petrenko"
GROUP = "PZ-11"


# Три класи без спільного предка: поліморфізм через однаковий інтерфейс
class Expense:
    def __init__(self, category, amount):
        self.category = category
        self.amount = amount

    def balance_change(self):
        return -self.amount


class Income:
    def __init__(self, source, amount):
        self.source = source
        self.amount = amount

    def balance_change(self):
        return self.amount


class Transfer:
    def __init__(self, from_card, to_card, amount):
        self.from_card = from_card
        self.to_card = to_card
        self.amount = amount

    def balance_change(self):
        return 0


print(f"{NAME}, {GROUP}")

items = []
with open("data/expenses.csv", encoding="utf-8", newline="") as f:
    for row in csv.DictReader(f):
        items.append(Expense(row["category"], float(row["amount"])))

items.append(Income("scholarship", 2600.00))
items.append(Income("part-time job", 800.00))
items.append(Transfer("card A", "card B", 500.00))

totals = {"Income": 0.0, "Expense": 0.0, "Transfer": 0.0}
balance = 0.0
for item in items:
    change = item.balance_change()      # без перевірки типу
    totals[type(item).__name__] += change
    balance += change

print(f"income:    {totals['Income']:9.2f}")
print(f"expenses:  {totals['Expense']:9.2f}")
print(f"transfers: {totals['Transfer']:9.2f}")
print(f"balance:   {balance:9.2f}")
