# Завдання 5. Деструктор і друге посилання на об’єкт
from task1 import OWNER, read_balance
from task3 import Wallet as BaseWallet


class Wallet(BaseWallet):
    def __del__(self):
        owner = getattr(self, "_owner", None)
        if owner is not None:
            print(f"wallet of {owner} deleted")


def main():
    print(f"{OWNER}, IT-32")
    balance = read_balance("Твій початковий баланс (грн): ")

    print("1. Видаляємо єдине посилання")
    wallet = Wallet(OWNER, balance)
    del wallet
    print("Після del wallet")

    print("2. Є друге посилання")
    wallet = Wallet(OWNER, balance)
    other = wallet
    del wallet
    print(f"other досі існує: {other.owner}, {other.balance:.2f} грн")
    del other
    print("Після del other")


if __name__ == "__main__":
    try:
        main()
        print("3. Об’єкт залишається до завершення програми")
        final_wallet = Wallet(OWNER, 0)
        print("Кінець програми")
    except (ValueError, EOFError) as error:
        raise SystemExit(f"Помилка: {error}")
