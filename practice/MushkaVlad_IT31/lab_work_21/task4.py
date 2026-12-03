class Expense:
    def __init__(self, amount):
        self.amount = float(amount)

    def balance_change(self):
        return -self.amount


class Income:
    def __init__(self, amount, source):
        self.amount = float(amount)
        self.source = source

    def balance_change(self):
        return self.amount


class Transfer:
    def __init__(self, amount):
        self.amount = float(amount)

    def balance_change(self):
        return 0


# Список доходів, витрат і переказів
transactions = [
    Income(2600, "scholarship"),
    Expense(35),
    Expense(38),
    Transfer(35),
    Transfer(200),
]

income_total = 0
expenses_total = 0
transfers_total = 0

# Поліморфізм: викликаємо однаковий метод для різних класів
for transaction in transactions:
    change = transaction.balance_change()

    if change > 0:
        income_total += change
    elif change < 0:
        expenses_total += change
    else:
        transfers_total += transaction.amount

balance = income_total + expenses_total

print("Влад Мушка, IT31")
print(f"income:    {income_total:8.2f}")
print(f"expenses:  {expenses_total:8.2f}")
print(f"transfers: {transfers_total:8.2f}")
print(f"balance:   {balance:8.2f}")