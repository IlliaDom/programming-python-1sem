import sys

import requests

NAME = "Ivan Petrenko"
GROUP = "PZ-11"

# Змініть на своє місто та його координати
CITY = "Kyiv"
LAT = 50.45
LON = 30.52

URL = "https://api.open-meteo.com/v1/forecast"

print(f"{NAME}, {GROUP}")

params = {
    "latitude": LAT,
    "longitude": LON,
    "current": "temperature_2m,wind_speed_10m",
}

try:
    response = requests.get(URL, params=params, timeout=10)
    response.raise_for_status()
    data = response.json()
    current = data["current"]
    units = data["current_units"]
    temp = current["temperature_2m"]
    wind = current["wind_speed_10m"]
except requests.RequestException as e:
    print(f"request failed: {e}", file=sys.stderr)
    sys.exit(1)
except (KeyError, ValueError) as e:
    print(f"unexpected response format: {e!r}", file=sys.stderr)
    sys.exit(1)

print(f"{CITY} ({LAT}, {LON}): {temp} {units['temperature_2m']}, "
      f"wind {wind} {units['wind_speed_10m']}")
