import csv


class Wallet:
    def __init__(self, owner, balance):
        if not owner.strip():
            raise ValueError("Ім'я власника не може бути порожнім")

        if balance < 0:
            raise ValueError("Баланс не може бути від'ємним")

        self.owner = owner
        self.__balance = round(balance, 2)

    @property
    def balance(self):
        return self.__balance

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Сума повинна бути додатною")

        if amount > self.__balance:
            raise ValueError("Недостатньо коштів")

        self.__balance = round(self.__balance - amount, 2)


wallet = Wallet("Nikita Krilovets", 5000)

print(f"Початковий бюджет: {wallet.balance} грн")

with open("data/expenses.csv", "r", encoding="utf-8") as file:
    reader = csv.DictReader(file, delimiter=";")

    for row in reader:
        date = row["# date"]
        category = row["category"]
        amount = float(row["amount"])
        description = row["description"]

        try:
            wallet.withdraw(amount)
            print(
                f"{date} | {category} | -{amount:.2f} грн | "
                f"{description} | Залишок: {wallet.balance:.2f} грн"
            )

        except ValueError:
            print(f"Недостатньо коштів на витрату: {category} ({amount} грн)")
            break

print(f"\nЗалишок коштів: {wallet.balance:.2f} грн")