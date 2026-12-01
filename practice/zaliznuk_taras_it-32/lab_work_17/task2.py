import csv
import sys

import requests

NAME = "Ivan Petrenko"
GROUP = "PZ-11"

URL = "https://bank.gov.ua/NBUStatService/v1/statdirectory/exchange"
CSV_PATH = "data/expenses.csv"

# Режим для демонстрації помилок (завдання 4):
#   python3 task2.py            - звичайна робота
#   python3 task2.py 404        - неіснуюча адреса
#   python3 task2.py timeout    - таймаут 0.001 с
#   python3 task2.py offline    - недоступний хост (або вимкніть Wi-Fi)
mode = sys.argv[1] if len(sys.argv) > 1 else "normal"
url = URL
timeout = 10
if mode == "404":
    url = URL + "-not-exists"
elif mode == "timeout":
    timeout = 0.001
elif mode == "offline":
    url = "https://no-such-host.invalid/exchange"


def get_rate(valcode):
    """Повертає (курс, дата) для валюти за кодом valcode."""
    response = requests.get(url, params={"valcode": valcode, "json": ""}, timeout=timeout)
    response.raise_for_status()
    data = response.json()
    if not data:
        raise ValueError(f"empty response for {valcode}")
    return data[0]["rate"], data[0]["exchangedate"]


print(f"{NAME}, {GROUP}")

with open(CSV_PATH, encoding="utf-8", newline="") as f:
    total = sum(float(row["amount"]) for row in csv.DictReader(f))

try:
    usd, date_usd = get_rate("USD")
    eur, date_eur = get_rate("EUR")
except requests.Timeout:
    print("error: request timed out", file=sys.stderr)
    sys.exit(1)
except requests.ConnectionError as e:
    print(f"error: no connection to the server: {e}", file=sys.stderr)
    sys.exit(1)
except requests.HTTPError as e:
    code = e.response.status_code if e.response is not None else "?"
    print(f"error: server returned HTTP {code}: {e}", file=sys.stderr)
    sys.exit(1)
except requests.RequestException as e:
    print(f"error: request failed: {e}", file=sys.stderr)
    sys.exit(1)
except (ValueError, KeyError) as e:
    print(f"error: unexpected response: {e}", file=sys.stderr)
    sys.exit(1)

print(f"rate date: {date_usd}")
print(f"total: {total:.2f} UAH = {total / usd:.2f} USD = {total / eur:.2f} EUR")
