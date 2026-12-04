# Завдання 3. Властивості owner, balance та is_empty
from task1 import OWNER, money, read_balance


class Wallet:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    @property
    def owner(self):
        return self._owner

    @owner.setter
    def owner(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Ім’я власника не може бути порожнім.")
        self._owner = value.strip()

    @property
    def balance(self):
        return self.__balance

    @balance.setter
    def balance(self, value):
        self.__balance = money(value)

    @property
    def is_empty(self):
        return self.__balance == 0

    def deposit(self, amount):
        amount = money(amount)
        if amount <= 0:
            raise ValueError("Поповнення має бути додатним.")
        self.balance += amount

    def withdraw(self, amount):
        amount = money(amount)
        if amount <= 0:
            raise ValueError("Списання має бути додатним.")
        if amount > self.balance:
            raise ValueError("Недостатньо коштів.")
        self.balance -= amount


def main():
    print(f"{OWNER}, IT-32")
    wallet = Wallet(OWNER, read_balance("Твій початковий баланс (грн): "))
    print(f"Початковий баланс: {wallet.balance:.2f} грн")
    wallet.balance = "1200.555"
    print(f"Після демонстраційного присвоєння 1200.555: {wallet.balance:.2f}")
    for attribute, value in [("balance", -1), ("owner", ""), ("is_empty", True)]:
        try:
            setattr(wallet, attribute, value)
        except (ValueError, AttributeError) as error:
            print(f"{type(error).__name__}: {error}")
    print(f"Власник: {wallet.owner}; баланс: {wallet.balance:.2f}; is_empty: {wallet.is_empty}")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, EOFError) as error:
        raise SystemExit(f"Помилка: {error}")
