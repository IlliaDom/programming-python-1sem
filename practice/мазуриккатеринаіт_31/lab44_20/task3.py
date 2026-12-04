# Завдання 3. Поліморфний підрахунок витрат
import csv
from datetime import date
from decimal import Decimal
from pathlib import Path

CSV_PATH = Path(__file__).resolve().parent / "data" / "expenses.csv"


class Expense:
    def __init__(self, date, category, amount):
        self.date = date
        self.category = category
        self.amount = Decimal(str(amount))
        if not self.amount.is_finite() or self.amount < 0:
            raise ValueError("Некоректна сума витрати.")

    def monthly_cost(self):
        return self.amount


class RecurringExpense(Expense):
    def __init__(self, date, category, amount, times_per_month):
        super().__init__(date, category, amount)
        if not isinstance(times_per_month, int) or times_per_month < 1:
            raise ValueError("Кількість повторень має бути додатним цілим числом.")
        self.times_per_month = times_per_month

    def monthly_cost(self):
        return super().monthly_cost() * self.times_per_month


class SharedExpense(Expense):
    def __init__(self, date, category, amount, people):
        super().__init__(date, category, amount)
        if not isinstance(people, int) or people < 1:
            raise ValueError("Кількість людей має бути додатним цілим числом.")
        self.people = people

    def monthly_cost(self):
        return super().monthly_cost() / self.people


def load_records():
    records = []
    headers = {"date;category;amount;note", "date;category;amount;comment"}
    with CSV_PATH.open(encoding="utf-8-sig", newline="") as file:
        for line in file:
            line = line.strip()
            if not line or line.startswith("#") or line.lower() in headers:
                continue
            when, category, amount, _ = next(csv.reader([line], delimiter=";", strict=True))
            records.append((date.fromisoformat(when), category, Decimal(amount)))
    return records


def choose_record(records, prompt):
    number = int(input(prompt))
    if not 1 <= number <= len(records):
        raise ValueError("Номер запису виходить за межі списку.")
    return records[number - 1]


def read_expenses():
    records = load_records()
    print("Записи з твого CSV:")
    for index, (when, category, amount) in enumerate(records, 1):
        print(f"{index:2}. {when:%d.%m.%Y} {category} {amount:.2f} грн")

    expenses = []
    for index in range(1, 3):
        record = choose_record(records, f"Номер разової витрати №{index}: ")
        expenses.append(Expense(*record))
    for index in range(1, 3):
        record = choose_record(records, f"Номер регулярної витрати №{index}: ")
        times = int(input("Скільки разів на місяць: "))
        expenses.append(RecurringExpense(*record, times))
    for index in range(1, 3):
        record = choose_record(records, f"Номер спільної витрати №{index}: ")
        people = int(input("На скількох людей ділиться сума: "))
        expenses.append(SharedExpense(*record, people))
    return expenses


def print_monthly_total(expenses):
    total = Decimal(0)
    for expense in expenses:
        cost = expense.monthly_cost()
        total += cost
        print(f"{type(expense).__name__}: {expense.category} → {cost:.2f} грн/міс.")
    print(f"Місячна вартість: {total:.2f} грн")
    return total


def main():
    print("Bohdana Tsykhovych, IT-32")
    print_monthly_total(read_expenses())


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, EOFError, csv.Error) as error:
        raise SystemExit(f"Помилка: {error}")
