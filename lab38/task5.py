import requests
import json
import os
import sys
from datetime import datetime, timedelta

URL = "https://bank.gov.ua/NBUStatService/v1/statdirectory/exchange"
CACHE_DIR = "cache"
CACHE_FILE = os.path.join(CACHE_DIR, "rates.json")

try:
    os.makedirs(CACHE_DIR, exist_ok=True)

    if os.path.exists(CACHE_FILE):
        with open(CACHE_FILE, encoding="utf-8") as file:
            cache = json.load(file)

        saved_time = datetime.fromisoformat(cache["saved_at"])

        if datetime.now() - saved_time < timedelta(hours=1):
            rates = cache["rates"]
            print("Джерело: кеш")
        else:
            rates = None
    else:
        rates = None

    if rates is None:
        response = requests.get(
            URL,
            params={"json": ""},
            timeout=10
        )
        response.raise_for_status()
        rates = response.json()

        cache = {
            "saved_at": datetime.now().isoformat(),
            "rates": rates
        }

        with open(CACHE_FILE, "w", encoding="utf-8") as file:
            json.dump(cache, file, ensure_ascii=False, indent=4)

        print("Джерело: API")

    print("Кількість валют:", len(rates))

    for currency in rates:
        if currency["cc"] in ["USD", "EUR"]:
            print(currency["cc"], currency["rate"])

except requests.RequestException as error:
    print(f"Помилка запиту: {error}", file=sys.stderr)
    sys.exit(1)
except (OSError, ValueError, KeyError) as error:
    print(f"Помилка кешу: {error}", file=sys.stderr)
    sys.exit(1)
