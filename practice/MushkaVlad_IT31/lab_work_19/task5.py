class Wallet:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    def __del__(self):
        print(f"Wallet of {self.owner} deleted")


print("Case 1: Delete object")
wallet = Wallet("Vlad", 100)
del wallet

print("\nCase 2: Multiple references")
wallet = Wallet("Vlad", 200)
other = wallet
del wallet
print("Object still exists through another reference")
del other

print("\nCase 3: Program termination")
wallet = Wallet("Vlad", 300)
print("Program is ending")
