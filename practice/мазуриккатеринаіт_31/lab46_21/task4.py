# Завдання 4. Поліморфізм без спільного базового класу
from decimal import Decimal, InvalidOperation

from task1 import Expense as ExpenseRecord, load_csv


class Expense:
    def __init__(self, amount):
        self.amount = amount

    def balance_change(self):
        return -self.amount


class Income:
    def __init__(self, amount):
        self.amount = amount

    def balance_change(self):
        return self.amount


class Transfer:
    def __init__(self, amount):
        self.amount = amount

    def balance_change(self):
        return Decimal(0)


def read_amount(prompt):
    value = input(prompt).strip().replace(",", ".")
    if not ExpenseRecord.is_valid_amount(value):
        raise ValueError("Введи невід’ємну скінченну суму.")
    return Decimal(value)


def main():
    print("Bohdana Tsykhovych, IT-32")
    expenses = load_csv()
    months = sorted({expense.date[:7] for expense in expenses})
    print("Місяці в CSV:", ", ".join(months))
    month = input("Місяць для балансу YYYY-MM: ").strip()
    if month not in months:
        raise ValueError("Обери місяць, який є у CSV.")
    income = read_amount("Твій загальний дохід за цей місяць (грн): ")
    transfer = read_amount("Переказ між власними картками (грн, або 0): ")
    operations = [Income(income), Transfer(transfer)]
    operations.extend(Expense(Decimal(str(item.amount))) for item in expenses
                      if item.date.startswith(month + "-"))

    balance = Decimal(0)
    income_total = Decimal(0)
    expense_total = Decimal(0)
    for operation in operations:
        change = operation.balance_change()
        balance += change
        income_total += max(change, Decimal(0))
        expense_total += min(change, Decimal(0))

    print(f"income:    {income_total:.2f}")
    print(f"expenses:  {expense_total:.2f}")
    print("transfers: 0.00")
    print(f"balance:   {balance:.2f}")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, EOFError, InvalidOperation) as error:
        raise SystemExit(f"Помилка: {error}")
