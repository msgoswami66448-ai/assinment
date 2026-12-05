import csv
import time
from datetime import datetime
import requests

CITIES = {
    "Ahmedabad": (23.03, 72.58),
    "Surat": (21.17, 72.83),
    "Vadodara": (22.31, 73.18),
    "Rajkot": (22.30, 70.80),
    "Mumbai": (19.08, 72.88),
    "Delhi": (28.61, 77.21),
    "Pune": (18.52, 73.86),
    "Bengaluru": (12.97, 77.59),
    "Chennai": (13.08, 80.27),
    "Kolkata": (22.57, 88.36)
}

API_URL = "https://air-quality-api.open-meteo.com/v1/air-quality"
HISTORY_FILE = "aqi_history.csv"
ERROR_LOG = "aqi_errors.log"

# Assignment test settings. For hourly production runs, change to 3600.
INTERVAL_SECONDS = 20
ROUNDS = 3


def log_failure(message):
    timestamp = datetime.now().astimezone().isoformat(timespec="seconds")
    with open(ERROR_LOG, "a", encoding="utf-8") as log_file:
        log_file.write(f"{timestamp} | {message}\n")


def fetch_city(lat, lon, retries=3):
    """Fetch hourly PM2.5, retrying HTTP 429 and request failures."""
    params = {
        "latitude": lat,
        "longitude": lon,
        "hourly": "pm2_5",
        "forecast_days": 1,
        "timezone": "Asia/Kolkata"
    }

    for attempt in range(retries):
        try:
            response = requests.get(API_URL, params=params, timeout=10)

            if response.status_code == 429:
                message = f"HTTP 429 for ({lat}, {lon}), attempt {attempt + 1}/{retries}"
                log_failure(message)
                if attempt < retries - 1:
                    time.sleep(2 ** (attempt + 1))
                    continue
                response.raise_for_status()

            response.raise_for_status()
            return response.json()["hourly"]["pm2_5"]

        except requests.exceptions.RequestException as error:
            log_failure(
                f"RequestException for ({lat}, {lon}), "
                f"attempt {attempt + 1}/{retries}: {error}"
            )
            if attempt < retries - 1:
                time.sleep(2 ** (attempt + 1))

    return None


def run_once():
    """Fetch one current-hour reading per city and append ten rows."""
    file_exists = False
    try:
        with open(HISTORY_FILE, "r", newline="", encoding="utf-8") as existing:
            file_exists = bool(existing.readline())
    except FileNotFoundError:
        pass

    now = datetime.now().astimezone()
    timestamp = now.isoformat(timespec="seconds")
    hour_index = now.hour

    with open(HISTORY_FILE, "a", newline="", encoding="utf-8") as file:
        fields = ["timestamp", "city", "pm2_5"]
        writer = csv.DictWriter(file, fieldnames=fields)

        if not file_exists:
            writer.writeheader()

        for city, (lat, lon) in CITIES.items():
            values = fetch_city(lat, lon)
            current_value = (
                values[hour_index]
                if values is not None and len(values) > hour_index
                else None
            )

            writer.writerow({
                "timestamp": timestamp,
                "city": city,
                "pm2_5": current_value
            })
            print(f"{city}: {current_value}")


def test_error_handling():
    """Exercise an API 400 and a connection error; both are logged."""
    global API_URL

    original_url = API_URL

    # The API rejects the invalid hourly variable with HTTP 400.
    API_URL = original_url
    bad_params_url = requests.Request(
        "GET",
        API_URL,
        params={
            "latitude": 23.03,
            "longitude": 72.58,
            "hourly": "not_a_variable",
            "forecast_days": 1,
            "timezone": "Asia/Kolkata"
        }
    ).prepare().url

    try:
        response = requests.get(bad_params_url, timeout=10)
        response.raise_for_status()
    except requests.exceptions.RequestException as error:
        log_failure(f"Expected invalid-variable test failure (HTTP 400): {error}")
        print("Invalid-variable test captured:", error)

    # Exercise fetch_city retry/error logging against an unreachable host.
    API_URL = "https://this-host-does-not-exist.invalid/v1/air-quality"
    try:
        result = fetch_city(23.03, 72.58, retries=3)
        print("Unreachable-host test result:", result)
    finally:
        API_URL = original_url


if __name__ == "__main__":
    # Start a fresh log for this test run, then record the two required failure tests.
    with open(ERROR_LOG, "w", encoding="utf-8"):
        pass

    test_error_handling()

    for round_number in range(ROUNDS):
        print(f"\nAQI history round {round_number + 1}/{ROUNDS}")
        run_once()

        if round_number < ROUNDS - 1:
            time.sleep(INTERVAL_SECONDS)

    print(f"\nHistory job finished. Expected data rows: {len(CITIES) * ROUNDS}")
    print(f"History file: {HISTORY_FILE}")
    print(f"Error log: {ERROR_LOG}")
