import csv

NAME = "Ivan Petrenko"
GROUP = "PZ-11"
BUDGET = 6000  # ваш реальний місячний бюджет


class Wallet:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    @property
    def owner(self):
        return self.__owner

    @owner.setter
    def owner(self, value):
        if not value or not value.strip():
            raise ValueError("owner name can not be empty")
        self.__owner = value.strip()

    @property
    def balance(self):
        return self.__balance

    @balance.setter
    def balance(self, value):
        if value < 0:
            raise ValueError("balance can not be negative")
        self.__balance = round(value, 2)

    @property
    def is_empty(self):
        return self.__balance == 0

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("withdrawal must be positive")
        if amount > self.balance:
            raise ValueError(f"not enough money: balance {self.balance:.2f}, requested {amount:.2f}")
        self.balance = self.balance - amount


print(f"{NAME}, {GROUP}")

wallet = Wallet(NAME, BUDGET)
print(f"budget: {wallet.balance:.2f}")

processed = 0
with open("data/expenses.csv", encoding="utf-8", newline="") as f:
    for row in csv.DictReader(f):
        amount = float(row["amount"])
        try:
            wallet.withdraw(amount)
        except ValueError as e:
            print(f"stopped at {row['date']} {row['category']} {amount:.2f} ({row['comment']}): {e}")
            break
        processed += 1
    else:
        print("all expenses processed")

print(f"processed: {processed}")
print(f"balance left: {wallet.balance:.2f}")
