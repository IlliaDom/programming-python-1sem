NAME = "Ivan Petrenko"
GROUP = "PZ-11"


class Wallet:
    def __init__(self, owner, balance):
        self.owner = owner        # викликає сетер owner
        self.balance = balance    # викликає сетер balance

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

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("deposit must be positive")
        self.balance = self.balance + amount

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("withdrawal must be positive")
        if amount > self.balance:
            raise ValueError(f"not enough money: balance {self.balance:.2f}, requested {amount:.2f}")
        self.balance = self.balance - amount


print(f"{NAME}, {GROUP}")

wallet = Wallet(NAME, 1500)
print(wallet.balance)
wallet.balance = 1200.555
print(wallet.balance)
print("is_empty:", wallet.is_empty)

try:
    wallet.balance = -10
except ValueError as e:
    print("ValueError:", e)

try:
    wallet.owner = "   "
except ValueError as e:
    print("ValueError:", e)

try:
    wallet.is_empty = True
except AttributeError as e:
    print("AttributeError:", e)

wallet.balance = 0
print("is_empty:", wallet.is_empty)
