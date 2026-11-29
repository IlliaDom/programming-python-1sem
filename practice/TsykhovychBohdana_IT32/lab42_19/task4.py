# Завдання 4. Списання власних витрат із гаманця
import csv
from pathlib import Path

from task1 import OWNER, read_balance
from task3 import Wallet

CSV_PATH = Path(__file__).resolve().parent / "data" / "expenses.csv"


def main():
    print(f"{OWNER}, IT-32")
    budget = read_balance("Твій реальний місячний бюджет (грн): ")
    wallet = Wallet(OWNER, budget)
    count = 0
    headers = {"date;category;amount;note", "date;category;amount;comment"}
    with CSV_PATH.open(encoding="utf-8-sig", newline="") as file:
        for line in file:
            line = line.strip()
            if not line or line.startswith("#") or line.lower() in headers:
                continue
            date, category, amount, comment = next(csv.reader([line], delimiter=";", strict=True))
            try:
                wallet.withdraw(amount)
            except ValueError as error:
                print(f"Зупинка на витраті {date} {category} {amount} ({comment}): {error}")
                break
            count += 1
            print(f"{date} {category}: -{amount} грн; залишок {wallet.balance:.2f}")
    print(f"Оброблено витрат: {count}")
    print(f"Списано: {budget - wallet.balance:.2f} грн")
    print(f"Залишок: {wallet.balance:.2f} грн")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, EOFError, csv.Error) as error:
        raise SystemExit(f"Помилка: {error}")
