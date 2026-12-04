# Завдання 4. Серіалізація date двома способами
import json
from datetime import date
from io import StringIO

DATE_FIELDS = ("date", "recorded_on")


def encode_date(value):
    if isinstance(value, date):
        return value.isoformat()
    raise TypeError(f"Object of type {type(value).__name__} is not JSON serializable")


def prepare_record(record):
    return {
        key: value.isoformat() if isinstance(value, date) else value
        for key, value in record.items()
    }


def restore_record(record):
    for key in DATE_FIELDS:
        if key in record:
            record[key] = date.fromisoformat(record[key])
    return record


def main():
    print("Bohdana Tsykhovych, IT-32", flush=True)
    original = {
        "date": date(2026, 10, 4),
        "recorded_on": date.today(),
        "category": "coffee",
        "amount": 85.0,
    }

    try:
        json.dumps(original)
    except TypeError as error:
        print(f"TypeError: {error}")

    encoded = json.dumps(original, default=encode_date, ensure_ascii=False)
    decoded = restore_record(json.loads(encoded))
    print(f"default=: equal={decoded == original}, type={type(decoded['date']).__name__}")

    with StringIO() as stream:
        json.dump(prepare_record(original), stream, ensure_ascii=False)
        stream.seek(0)
        decoded = restore_record(json.load(stream))
    print(f"custom: equal={decoded == original}, type={type(decoded['date']).__name__}")


if __name__ == "__main__":
    main()
