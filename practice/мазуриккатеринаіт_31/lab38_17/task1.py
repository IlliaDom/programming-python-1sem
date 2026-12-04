# Завдання 1. Перший запит до НБУ
import sys
from decimal import Decimal, InvalidOperation

import requests

NBU_URL = "https://bank.gov.ua/NBUStatService/v1/statdirectory/exchange"
STUDENT = "Bohdana Tsykhovych, IT-32"
TIMEOUT = 10


def fetch_rates(*, url=NBU_URL, valcode=None, timeout=TIMEOUT):
    params = {"json": ""}
    if valcode is not None:
        params["valcode"] = valcode
    response = requests.get(url, params=params, timeout=timeout)
    response.raise_for_status()
    rates = response.json()
    if not isinstance(rates, list) or not rates or not all(
        isinstance(item, dict) for item in rates
    ):
        raise ValueError("НБУ повернув неочікувані дані.")
    return response, rates


def currency_rate(rates, code):
    for item in rates:
        if item.get("cc") == code:
            try:
                rate = Decimal(str(item["rate"]))
                rate_date = item["exchangedate"]
                if not rate.is_finite() or rate <= 0 or not isinstance(rate_date, str):
                    raise ValueError
            except (InvalidOperation, KeyError, ValueError) as error:
                raise ValueError(f"Некоректний курс або дата для {code}.") from error
            return rate, rate_date
    raise ValueError(f"У відповіді НБУ немає курсу {code}.")


def main(url=NBU_URL):
    print(STUDENT, flush=True)
    try:
        response, rates = fetch_rates(url=url)
        print("status:", response.status_code)
        print("content-type:", response.headers.get("Content-Type", "невідомий"))
        print("currencies:", len(rates))
        for code in ("USD", "EUR"):
            rate, rate_date = currency_rate(rates, code)
            print(f"{code}: {rate:.4f} UAH ({rate_date})")
    except (requests.RequestException, ValueError) as error:
        print(f"Помилка запиту до НБУ: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
