class Wallet:
    def __init__(self, owner, balance):
        self.owner = owner
        self.__balance = balance

    def deposit(self, amount):
        self.__balance += amount

    def withdraw(self, amount):
        if amount > self.__balance:
            raise ValueError("Недостатньо коштів")
        self.__balance -= amount

    def show_balance(self):
        print(f"Баланс: {self.__balance} грн")


wallet = Wallet("Karina Pikul", 1500)

wallet.deposit(500)
wallet.withdraw(200)
wallet.show_balance()

try:
    print(wallet.__balance)
except AttributeError as error:
    print("Помилка доступу:", error)

print("Доступ через name mangling:", wallet._Wallet__balance)
