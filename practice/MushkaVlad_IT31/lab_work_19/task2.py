class Wallet:
    def __init__(self, owner, balance):
        if not owner.strip():
            raise ValueError("Owner name cannot be empty")
        if balance < 0:
            raise ValueError("Balance cannot be negative")

        self.owner = owner
        self.__balance = round(balance, 2)

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit must be positive")
        self.__balance = round(self.__balance + amount, 2)

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal must be positive")
        if amount > self.__balance:
            raise ValueError("Insufficient funds")
        self.__balance = round(self.__balance - amount, 2)


wallet = Wallet("Vlad", 1500)

wallet.deposit(200)
wallet.withdraw(300)

print("Balance:", wallet._Wallet__balance)

try:
    print(wallet.__balance)
except AttributeError as error:
    print("Private attribute error:", error)

print("Access through name mangling:", wallet._Wallet__balance)
