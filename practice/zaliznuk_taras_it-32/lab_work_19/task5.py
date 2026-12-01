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

    def __del__(self):
        print(f"wallet of {self.owner} deleted")


print(f"{NAME}, {GROUP}")

print("--- 1. del wallet")
wallet = Wallet(NAME, 1500)
del wallet
print("after del wallet")

print("--- 2. two references")
wallet = Wallet(NAME, 1500)
other = wallet
del wallet
print("after del wallet (object is still referenced by other)")
del other
print("after del other")

print("--- 3. end of program")
last = Wallet(NAME, 1500)
print("end of program")
