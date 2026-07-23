import pandas as pd


def transform_weather(data):

    daily = data["daily"]

    df = pd.DataFrame({
        "date": daily["time"],
        "temperature_max": daily["temperature_2m_max"],
        "temperature_min": daily["temperature_2m_min"],
        "precipitation": daily["precipitation_sum"],
        "wind_speed_max": daily["wind_speed_10m_max"],
    })

    df["city"] = "Hanoi"

    # Sắp xếp lại cột
    df = df[
        [
            "date",
            "city",
            "temperature_max",
            "temperature_min",
            "precipitation",
            "wind_speed_max",
        ]
    ]

    return df