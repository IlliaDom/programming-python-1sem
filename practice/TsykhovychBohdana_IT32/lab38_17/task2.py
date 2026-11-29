# Завдання 2 і 4. Витрати у валюті та обробка помилок
import csv
import sys
from decimal import Decimal, InvalidOperation
from pathlib import Path

import requests

from task1 import NBU_URL, STUDENT, TIMEOUT, currency_rate, fetch_rates

EXPENSES_PATH = Path(__file__).resolve().parent / "data" / "expenses.csv"


def total_expenses(path):
    total = Decimal(0)
    headers = {"date;category;amount;note", "date;category;amount;comment"}
    with path.open(encoding="utf-8-sig", newline="") as file:
        for number, line in enumerate(file, 1):
            line = line.strip()
            if not line or line.startswith("#") or line.lower() in headers:
                continue
            try:
                _, _, amount_text, _ = next(csv.reader([line], delimiter=";", strict=True))
                amount = Decimal(amount_text)
                if not amount.is_finite():
                    raise ValueError
            except (csv.Error, InvalidOperation, ValueError) as error:
                raise ValueError(f"Некоректний запис у {path.name}, рядок {number}.") from error
            total += amount
    return total


def main(url=NBU_URL, timeout=TIMEOUT):
    print(STUDENT, flush=True)
    try:
        total = total_expenses(EXPENSES_PATH)
        _, usd_rates = fetch_rates(url=url, valcode="USD", timeout=timeout)
        _, eur_rates = fetch_rates(url=url, valcode="EUR", timeout=timeout)
        usd, usd_date = currency_rate(usd_rates, "USD")
        eur, eur_date = currency_rate(eur_rates, "EUR")
        if usd_date != eur_date:
            raise ValueError("НБУ повернув курси USD і EUR на різні дати.")
        print(f"rate date: {usd_date}")
        print(f"rates: 1 USD = {usd:.4f} UAH, 1 EUR = {eur:.4f} UAH")
        print(f"total: {total:.2f} UAH = {total / usd:.2f} USD = {total / eur:.2f} EUR")
    except requests.Timeout:
        print("Помилка: сервер не відповів у межах таймауту.", file=sys.stderr)
        return 1
    except requests.ConnectionError:
        print("Помилка: не вдалося підключитися до сервера НБУ.", file=sys.stderr)
        return 1
    except requests.HTTPError as error:
        status = error.response.status_code if error.response is not None else "невідомий"
        print(f"Помилка HTTP {status}: сервер відхилив запит.", file=sys.stderr)
        return 1
    except (requests.RequestException, OSError, ValueError) as error:
        print(f"Помилка: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
