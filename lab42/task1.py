class Wallet:
    def __init__(self, owner, balance):
        if not owner:
            raise ValueError("Ім'я власника не може бути порожнім")
        if balance < 0:
            raise ValueError("Баланс не може бути від'ємним")

        self.owner = owner
        self.balance = round(balance, 2)


wallet = Wallet("Karina Pikul", 1500)
print(f"Власник: {wallet.owner}")
print(f"Баланс: {wallet.balance} грн")

try:
    wallet2 = Wallet("", 100)
except ValueError as error:
    print("Помилка:", error)

try:
    wallet3 = Wallet("Karina Pikul", -100)
except ValueError as error:
    print("Помилка:", error)
