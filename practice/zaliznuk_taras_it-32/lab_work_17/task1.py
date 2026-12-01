import sys

import requests

NAME = "Ivan Petrenko"
GROUP = "PZ-11"

URL = "https://bank.gov.ua/NBUStatService/v1/statdirectory/exchange"

print(f"{NAME}, {GROUP}")

try:
    response = requests.get(URL, params={"json": ""}, timeout=10)
    response.raise_for_status()
    rates = response.json()
except requests.RequestException as e:
    print(f"request failed: {e}", file=sys.stderr)
    sys.exit(1)

print("status:", response.status_code)
print("content-type:", response.headers.get("Content-Type"))
print("currencies:", len(rates))

for code in ("USD", "EUR"):
    item = next((r for r in rates if r["cc"] == code), None)
    if item is None:
        print(f"{code}: not found", file=sys.stderr)
        sys.exit(1)
    print(f"{code}: {item['rate']} UAH (date: {item['exchangedate']})")
