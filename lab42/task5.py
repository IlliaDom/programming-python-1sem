class Wallet:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    def __del__(self):
        print(f"Гаманець {self.owner} видалено")


wallet = Wallet("Karina Pikul", 5000)

print("Створили гаманець")

other = wallet
print("Створили друге посилання")

del wallet
print("Видалили перше посилання")

del other
print("Видалили друге посилання")
