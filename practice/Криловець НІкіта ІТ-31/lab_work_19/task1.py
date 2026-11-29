class Wallet:
    def __init__(self, owner, balance):
        if not owner.strip():
            raise ValueError("Ім'я власника не може бути порожнім")

        if balance < 0:
            raise ValueError("Баланс не може бути від'ємним")

        self.owner = owner
        self.balance = round(balance, 2)


wallet = Wallet("Nikita Krilovets", 5000)

print(f"Власник: {wallet.owner}")
print(f"Баланс: {wallet.balance} грн")

try:
    wallet2 = Wallet("", 1000)
except ValueError as error:
    print(f"Помилка: {error}")

try:
    wallet3 = Wallet("Nikita Krilovets", -500)
except ValueError as error:
    print(f"Помилка: {error}")