NAME = "Ivan Petrenko"
GROUP = "PZ-11"


class Wallet:
    def __init__(self, owner, balance):
        if not owner or not owner.strip():
            raise ValueError("owner name can not be empty")
        if balance < 0:
            raise ValueError("initial balance can not be negative")
        self.owner = owner
        self.__balance = round(balance, 2)

    def get_balance(self):
        return self.__balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("deposit must be positive")
        self.__balance = round(self.__balance + amount, 2)

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("withdrawal must be positive")
        if amount > self.__balance:
            raise ValueError(f"not enough money: balance {self.__balance:.2f}, requested {amount:.2f}")
        self.__balance = round(self.__balance - amount, 2)


print(f"{NAME}, {GROUP}")

wallet = Wallet(NAME, 1500)
wallet.deposit(500)
wallet.withdraw(300)
print("balance:", wallet.get_balance())

try:
    wallet.withdraw(10000)
except ValueError as e:
    print("withdraw error:", e)

try:
    print(wallet.__balance)
except AttributeError as e:
    print("AttributeError:", e)

# Python перейменовує __balance у _Wallet__balance всередині класу
# (name mangling), тому за старим іменем атрибута ззовні немає.
# Це лише уникнення випадкового доступу, а не справжній захист.
print("via _Wallet__balance:", wallet._Wallet__balance)
print("instance dict:", wallet.__dict__)
