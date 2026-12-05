import csv

import requests 

FORECAST_URL = "https://api.open-meteo.com/v1/forecast"


def fetch_forecast(lat, lon):
    """Fetch a 7-day forecast; return JSON or None on request failure."""
    params = {
        "latitude": lat,
        "longitude": lon,
        "daily": "temperature_2m_max,temperature_2m_min,precipitation_sum",
        "forecast_days": 7,
        "timezone": "Asia/Kolkata"
    }

    try:
        response = requests.get(
            FORECAST_URL,
            params=params,
            timeout=10
        )
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as error:
        print(f"Forecast request failed: {error}")
        return None


def print_csv_brief(csv_path="gujarat_forecast.csv"):
    with open(csv_path, "r", newline="", encoding="utf-8") as file:
        rows = list(csv.DictReader(file))

    if not rows:
        print("The forecast CSV contains no data.")
        return

    hottest = max(rows, key=lambda row: float(row["temp_max_c"]))
    rain_by_city = {}

    for row in rows:
        city = row["city"]
        rain_by_city[city] = rain_by_city.get(city, 0.0) + float(row["rain_mm"])

    wettest_city = max(rain_by_city, key=rain_by_city.get)

    print(
        "Hottest city-day: "
        f"{hottest['city']} on {hottest['date']} "
        f"({float(hottest['temp_max_c']):.1f} °C)"
    )
    print(
        "City with most total rain: "
        f"{wettest_city} ({rain_by_city[wettest_city]:.1f} mm)"
    )


if __name__ == "__main__":
    print_csv_brief()

    print("\nTesting valid forecast call for Bhuj:")
    bhuj_data = fetch_forecast(23.25, 69.67)
    print("Bhuj request successful:", bhuj_data is not None)

    print("\nTesting an intentionally unreachable host:")
    try:
        response = requests.get(
            "https://this-host-should-not-exist.invalid/",
            timeout=10
        )
        response.raise_for_status()
    except requests.exceptions.RequestException as error:
        print(f"Expected test failure: {error}")
        failed_result = None
