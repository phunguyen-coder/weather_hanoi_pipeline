from extract import fetch_weather
from transform import transform_weather
from load import load_weather_upsert
from config import CONNECTION_STRING

def main():
    data = fetch_weather()
    df = transform_weather(data)
    load_weather_upsert(df, CONNECTION_STRING)

if __name__ == "__main__":
    main()