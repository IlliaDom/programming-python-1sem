# Завдання 3. Поточна погода в Луцьку
import math
import sys

import requests

from task1 import STUDENT, TIMEOUT

URL = "https://api.open-meteo.com/v1/forecast"
LATITUDE = 50.75
LONGITUDE = 25.34


def main():
    print(STUDENT, flush=True)
    params = {
        "latitude": LATITUDE,
        "longitude": LONGITUDE,
        "current": "temperature_2m,wind_speed_10m",
        "timezone": "Europe/Kyiv",
    }
    try:
        response = requests.get(URL, params=params, timeout=TIMEOUT)
        response.raise_for_status()
        weather = response.json()
        current = weather["current"]
        units = weather["current_units"]
        temperature = float(current["temperature_2m"])
        wind = float(current["wind_speed_10m"])
        if not math.isfinite(temperature) or not math.isfinite(wind) or wind < 0:
            raise ValueError("некоректні значення температури або вітру")
        print(f"Lutsk ({LATITUDE}, {LONGITUDE}): "
              f"{temperature:.1f} {units['temperature_2m']}, "
              f"wind {wind:.1f} {units['wind_speed_10m']}")
        print("local time:", current["time"])
    except (requests.RequestException, KeyError, TypeError, ValueError) as error:
        print(f"Помилка отримання погоди: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
