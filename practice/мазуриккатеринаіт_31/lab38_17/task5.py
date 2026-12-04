# Завдання 5. Кеш курсів НБУ на одну годину
import json
import sys
import time
from pathlib import Path

import requests

from task1 import NBU_URL, STUDENT, currency_rate, fetch_rates

CACHE = Path(__file__).resolve().parent / "cache" / "rates.json"
MAX_AGE_SECONDS = 3600


def read_fresh_cache(path):
    try:
        with path.open(encoding="utf-8") as file:
            cache = json.load(file)
        age = time.time() - cache["fetched_at"]
        if 0 <= age < MAX_AGE_SECONDS:
            rates = cache["rates"]
            currency_rate(rates, "USD")
            currency_rate(rates, "EUR")
            return rates, age
    except (FileNotFoundError, ValueError, KeyError, TypeError, AttributeError):
        pass
    return None


def main(url=NBU_URL, cache_path=CACHE):
    print(STUDENT, flush=True)
    try:
        cached = read_fresh_cache(cache_path)
        if cached is not None:
            rates, age = cached
            print(f"source: cache (age {int(age)} s)")
        else:
            _, rates = fetch_rates(url=url)
            currency_rate(rates, "USD")
            currency_rate(rates, "EUR")
            cache_path.parent.mkdir(parents=True, exist_ok=True)
            with cache_path.open("w", encoding="utf-8") as file:
                json.dump({"fetched_at": time.time(), "rates": rates}, file,
                          indent=2, ensure_ascii=False)
            print("source: api (cache saved)")
        for code in ("USD", "EUR"):
            rate, rate_date = currency_rate(rates, code)
            print(f"{code}: {rate:.4f} UAH ({rate_date})")
    except (requests.RequestException, OSError, ValueError) as error:
        print(f"Помилка отримання курсів: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
