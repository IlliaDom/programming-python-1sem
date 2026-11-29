import csv


class Wallet:
    def __init__(self, owner, balance):
        if not owner.strip():
            raise ValueError("Owner name cannot be empty")
        if balance < 0:
            raise ValueError("Balance cannot be negative")

        self.owner = owner
        self.balance = balance

    @property
    def balance(self):
        return self.__balance

    @balance.setter
    def balance(self, value):
        if value < 0:
            raise ValueError("Balance cannot be negative")
        self.__balance = round(value, 2)

    def withdraw(self, amount):
        if amount > self.balance:
            raise ValueError("Insufficient funds")
        self.balance -= amount


budget = float(input("Enter your monthly budget (UAH): "))
wallet = Wallet("Vlad", budget)

print(f"\nWallet owner: {wallet.owner}")
print(f"Initial budget: {wallet.balance:.2f} UAH")

with open("lab_work_19/data/expenses.csv", encoding="utf-8", newline="") as file:
    reader = csv.DictReader(file, delimiter=";")

    for expense in reader:
        amount = float(expense["amount"])
        description = expense.get("note") or expense.get("category", "Expense")

        try:
            wallet.withdraw(amount)
            print(f"Paid: {description} — {amount:.2f} UAH")
            print(f"Remaining: {wallet.balance:.2f} UAH")
        except ValueError as error:
            print(f"\nCannot pay: {description} — {amount:.2f} UAH")
            print(error)
            break

print(f"\nFinal balance: {wallet.balance:.2f} UAH")
