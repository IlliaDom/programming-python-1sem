# Завдання 2. Приватний баланс і перетворення імені
from task1 import OWNER, money, read_balance


class Wallet:
    def __init__(self, owner, balance):
        if not isinstance(owner, str) or not owner.strip():
            raise ValueError("Ім’я власника не може бути порожнім.")
        checked_balance = money(balance)
        self.owner = owner.strip()
        self.__balance = checked_balance

    def deposit(self, amount):
        amount = money(amount)
        if amount <= 0:
            raise ValueError("Поповнення має бути додатним.")
        self.__balance += amount

    def withdraw(self, amount):
        amount = money(amount)
        if amount <= 0:
            raise ValueError("Списання має бути додатним.")
        if amount > self.__balance:
            raise ValueError("Недостатньо коштів.")
        self.__balance -= amount


def main():
    print(f"{OWNER}, IT-32")
    wallet = Wallet(OWNER, read_balance("Твій початковий баланс (грн): "))
    wallet.deposit(100)
    wallet.withdraw(50)
    print("Після демонстраційних +100 і -50 грн:", wallet._Wallet__balance)
    try:
        print(wallet.__balance)
    except AttributeError as error:
        print(f"AttributeError: {error}")
    print("wallet._Wallet__balance:", wallet._Wallet__balance)
    try:
        wallet.withdraw(wallet._Wallet__balance + 1)
    except ValueError as error:
        print(f"ValueError: {error}")
    print("Баланс після відхиленої операції:", wallet._Wallet__balance)


if __name__ == "__main__":
    try:
        main()
    except (ValueError, EOFError) as error:
        raise SystemExit(f"Помилка: {error}")
