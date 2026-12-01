import json
import os
import sys
import time

import requests

NAME = "Ivan Petrenko"
GROUP = "PZ-11"

URL = "https://bank.gov.ua/NBUStatService/v1/statdirectory/exchange"
CACHE_PATH = "cache/rates.json"
MAX_AGE = 3600  # 1 година

print(f"{NAME}, {GROUP}")


def load_cache():
    """Повертає (дані, вік у секундах) або None, якщо кешу немає/він прострочений/пошкоджений."""
    try:
        with open(CACHE_PATH, encoding="utf-8") as f:
            cache = json.load(f)
        age = time.time() - cache["saved_at"]
        if 0 <= age < MAX_AGE:
            return cache["data"], age
    except (OSError, json.JSONDecodeError, KeyError, TypeError):
        pass
    return None


cached = load_cache()
if cached is not None:
    rates, age = cached
    print(f"source: cache (age {age:.0f} s)")
else:
    try:
        response = requests.get(URL, params={"json": ""}, timeout=10)
        response.raise_for_status()
        rates = response.json()
    except requests.RequestException as e:
        print(f"request failed: {e}", file=sys.stderr)
        sys.exit(1)

    os.makedirs(os.path.dirname(CACHE_PATH), exist_ok=True)
    with open(CACHE_PATH, "w", encoding="utf-8") as f:
        json.dump({"saved_at": time.time(), "data": rates}, f, indent=2, ensure_ascii=False)
    print("source: api (cache saved)")

for code in ("USD", "EUR"):
    item = next((r for r in rates if r["cc"] == code), None)
    if item:
        print(f"{code}: {item['rate']} UAH ({item['exchangedate']})")
