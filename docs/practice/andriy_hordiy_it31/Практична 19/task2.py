class Wallet:
    def __init__(self, owner, balance):
        self.owner = owner
        self.__balance = balance
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
        else:
            raise ValueError("Неможливо поповнити баланс на від'ємну суму")
    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
        else:
            raise ValueError("Неможливо зняти більше коштів ніж є на балансі!")

myWallet = Wallet("Andriy", 100)

# print(myWallet.__balance)
print(myWallet._Wallet__balance)