import requests
import csv
import sys

URL = "https://bank.gov.ua/NBUStatService/v1/statdirectory/exchange"

if len(sys.argv) > 1 and sys.argv[1] == "connection":
    try:
        requests.get(
            "https://this-domain-does-not-exist.invalid",
            timeout=10
        )
    except requests.ConnectionError:
        print("Немає підключення до інтернету", file=sys.stderr)
        sys.exit(1)

if len(sys.argv) > 1 and sys.argv[1] == "http":
    try:
        response = requests.get(
            "https://bank.gov.ua/nonexistent-page",
            timeout=10
        )
        response.raise_for_status()
    except requests.HTTPError:
        print("Помилка HTTP: сторінку не знайдено", file=sys.stderr)
        sys.exit(1)

if len(sys.argv) > 1 and sys.argv[1] == "timeout":
    try:
        requests.get(URL, timeout=0.001)
    except requests.Timeout:
        print("Час очікування запиту перевищено", file=sys.stderr)
        sys.exit(1)

try:
    with open("data/expenses.csv", encoding="utf-8") as file:
        lines = [line for line in file if not line.startswith("#")]

    reader = csv.DictReader(
        lines,
        fieldnames=["date", "category", "amount", "note"],
        delimiter=";"
    )

    total_uah = sum(float(row["amount"]) for row in reader)

    print(f"Витрати: {total_uah:.2f} UAH")

    for code in ["USD", "EUR"]:
        response = requests.get(
            URL,
            params={"valcode": code, "json": ""},
            timeout=10
        )
        response.raise_for_status()

        rate = response.json()[0]["rate"]
        total_foreign = total_uah / rate

        print(f"Курс {code}: {rate}")
        print(f"Витрати в {code}: {total_foreign:.2f}")

except requests.RequestException as error:
    print(f"Помилка запиту: {error}", file=sys.stderr)
    sys.exit(1)
except (OSError, ValueError, KeyError) as error:
    print(f"Помилка обробки даних: {error}", file=sys.stderr)
    sys.exit(1)
