import requests
import sys

URL = "https://api.open-meteo.com/v1/forecast"

try:
    response = requests.get(
        URL,
        params={
            "latitude": 50.7472,
            "longitude": 25.3254,
            "current": "temperature_2m,wind_speed_10m"
        },
        timeout=10
    )

    response.raise_for_status()
    data = response.json()

    current = data["current"]

    print("Місто: Луцьк")
    print("Температура:", current["temperature_2m"], "°C")
    print("Швидкість вітру:", current["wind_speed_10m"], "км/год")

except requests.RequestException as error:
    print(f"Помилка запиту: {error}", file=sys.stderr)
    sys.exit(1)