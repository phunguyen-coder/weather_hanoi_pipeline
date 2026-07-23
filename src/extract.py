import requests
from datetime import date, timedelta


LATITUDE = 21.0285
LONGITUDE = 105.8542


def fetch_weather():

    end_date = date.today()
    start_date = end_date - timedelta(days=29)

    url = "https://archive-api.open-meteo.com/v1/archive"

    params = {
        "latitude": LATITUDE,
        "longitude": LONGITUDE,
        "start_date": start_date.isoformat(),
        "end_date": end_date.isoformat(),
        "daily": (
            "temperature_2m_max,"
            "temperature_2m_min,"
            "precipitation_sum,"
            "wind_speed_10m_max"
        ),
        "timezone": "Asia/Bangkok"
    }

    response = requests.get(url, params=params, timeout=30)

    response.raise_for_status()

    return response.json()