class Wallet:
    def __init__(self, owner, balance):
        if not owner.strip():
            raise ValueError("Owner cannot be empty")
        if balance < 0:
            raise ValueError("Balance cannot be negative")

        self.owner = owner
        self.balance = round(balance,2)
    def full_wallet(self):
        return f"+-----------------+\n|{self.owner:^17}|\n|{self.balance:^17}|\n+-----------------+"

good_wallet = Wallet("Andriy", 100)
print(good_wallet.full_wallet())

error_wallet1 = Wallet(" ", 100)
print(error_wallet1.balance)
error_wallet2 = Wallet("FDMF", -100)
print(error_wallet2.balance)

