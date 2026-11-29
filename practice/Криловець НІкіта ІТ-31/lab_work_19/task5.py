class Wallet:
    def __init__(self, owner, balance):
        if not owner.strip():
            raise ValueError("Ім'я власника не може бути порожнім")

        if balance < 0:
            raise ValueError("Баланс не може бути від'ємним")

        self.owner = owner
        self.balance = round(balance, 2)

    def __del__(self):
        print(f"wallet of {self.owner} deleted")


print("1. Видалення об'єкта")

wallet = Wallet("Nikita Krilovets", 1000)
del wallet

print("\n2. Видалення одного посилання")

wallet = Wallet("Nikita Krilovets", 2000)
other = wallet

del wallet

print("Об'єкт ще існує через посилання other")

del other

print("\n3. Видалення наприкінці програми")

wallet = Wallet("Nikita Krilovets", 3000)

print("Програма завершується")