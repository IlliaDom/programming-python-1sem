import csv


class Wallet:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    def withdraw(self, amount, expense):
        if amount > self.balance:
            print(f"Недостатньо коштів для витрати: {expense}")
            return False

        self.balance -= amount
        print(f"{expense}: -{amount} грн")
        return True


wallet = Wallet("Karina Pikul", 5000)

with open("data/expenses.csv", "r", encoding="utf-8") as file:
    reader = csv.DictReader(file, delimiter=";")

    for row in reader:
        amount = float(row["amount"])
        expense = row["note"]

        if not wallet.withdraw(amount, expense):
            break

print(f"Залишок: {wallet.balance:.2f} грн")
