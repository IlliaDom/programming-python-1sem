# Завдання 4. Запуск сценаріїв помилок через task2.py
import argparse
import sys

from task1 import NBU_URL, TIMEOUT
from task2 import main
from task3 import URL as WEATHER_URL


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Демонстрація обробки помилок HTTP")
    parser.add_argument("scenario", choices=("offline", "404", "timeout"))
    args = parser.parse_args()

    url = f"{WEATHER_URL}/missing-lab38" if args.scenario == "404" else NBU_URL
    timeout = 0.001 if args.scenario == "timeout" else TIMEOUT
    sys.exit(main(url=url, timeout=timeout))
