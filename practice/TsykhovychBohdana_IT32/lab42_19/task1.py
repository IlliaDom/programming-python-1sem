# Завдання 1. Конструктор з перевіркою
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP

OWNER = "Bohdana Tsykhovych"


def money(value):
    try:
        amount = Decimal(str(value).strip().replace(",", "."))
        if not amount.is_finite() or amount < 0:
            raise ValueError("Сума має бути невід’ємним скінченним числом.")
        return amount.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    except InvalidOperation as error:
        raise ValueError("Введи коректну суму.") from error


def read_balance(prompt):
    return money(input(prompt))


class Wallet:
    def __init__(self, owner, balance):
        if not isinstance(owner, str) or not owner.strip():
            raise ValueError("Ім’я власника не може бути порожнім.")
        checked_balance = money(balance)
        self.owner = owner.strip()
        self.balance = checked_balance


def main():
    print(f"{OWNER}, IT-32")
    wallet = Wallet(OWNER, read_balance("Твій початковий баланс (грн): "))
    print(f"Власник: {wallet.owner}; баланс: {wallet.balance:.2f} грн")
    for owner, balance in [("", 100), (OWNER, -1)]:
        try:
            Wallet(owner, balance)
        except ValueError as error:
            print(f"ValueError: {error}")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, EOFError) as error:
        raise SystemExit(f"Помилка: {error}")
