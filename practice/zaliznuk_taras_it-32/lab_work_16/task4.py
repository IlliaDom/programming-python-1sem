import json
import re
from datetime import date

NAME = "Ivan Petrenko"
GROUP = "PZ-11"

print(f"{NAME}, {GROUP}")

data = {"title": "Витрата", "when": date(2026, 11, 15), "amount": 99.0}

# 0. Помилка без обробки
try:
    json.dumps(data)
except TypeError as e:
    print(f"TypeError: {e}")

# 1. Параметр default=
def date_default(obj):
    if isinstance(obj, date):
        return obj.isoformat()
    raise TypeError(f"Object of type {type(obj).__name__} is not JSON serializable")

text1 = json.dumps(data, default=date_default, ensure_ascii=False)
print("method 1:", text1)

# 2. Власні функції: перед записом date -> str, після читання str -> date
ISO_DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")

def encode_dates(obj):
    if isinstance(obj, date):
        return obj.isoformat()
    if isinstance(obj, dict):
        return {k: encode_dates(v) for k, v in obj.items()}
    if isinstance(obj, list):
        return [encode_dates(v) for v in obj]
    return obj

def decode_dates(obj):
    if isinstance(obj, str) and ISO_DATE.match(obj):
        try:
            return date.fromisoformat(obj)
        except ValueError:
            return obj
    if isinstance(obj, dict):
        return {k: decode_dates(v) for k, v in obj.items()}
    if isinstance(obj, list):
        return [decode_dates(v) for v in obj]
    return obj

text2 = json.dumps(encode_dates(data), ensure_ascii=False)
restored = decode_dates(json.loads(text2))
print("method 2:", text2)

print("equal:", restored == data)
print("date is date object:", isinstance(restored["when"], date))
