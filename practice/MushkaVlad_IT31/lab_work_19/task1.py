class Wallet:
    def __init__(self, owner, balance):
        if not owner.strip():
            raise ValueError("Owner name cannot be empty")

        if balance < 0:
            raise ValueError("Balance cannot be negative")

        self.owner = owner
        self.balance = round(balance, 2)


# Заповни власне ім'я та початковий баланс
OWNER = "Vlad"
INITIAL_BALANCE = 1500.00

wallet = Wallet(OWNER, INITIAL_BALANCE)
print(f"Wallet owner: {wallet.owner}")
print(f"Initial balance: {wallet.balance:.2f}")

# Перевірка некоректних даних
try:
    Wallet("", 100)
except ValueError as error:
    print(f"Error: {error}")

try:
    Wallet("Test User", -100)
except ValueError as error:
    print(f"Error: {error}")
