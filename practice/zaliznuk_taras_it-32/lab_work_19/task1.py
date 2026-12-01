NAME = "Ivan Petrenko"
GROUP = "PZ-11"


class Wallet:
    def __init__(self, owner, balance):
        if not owner or not owner.strip():
            raise ValueError("owner name can not be empty")
        if balance < 0:
            raise ValueError("initial balance can not be negative")
        self.owner = owner
        self.balance = round(balance, 2)


print(f"{NAME}, {GROUP}")

wallet = Wallet(NAME, 1500.456)
print(f"created: {wallet.owner}, {wallet.balance}")

for owner, balance in (("", 100), (NAME, -50)):
    try:
        bad = Wallet(owner, balance)
    except ValueError as e:
        print(f"error for Wallet({owner!r}, {balance}): {e}")
