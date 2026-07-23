import os

POSTGRES = {
    "host": "db",
    "database": os.getenv("POSTGRES_DB"),
    "user": os.getenv("POSTGRES_USER"),
    "password": os.getenv("POSTGRES_PASSWORD"),
    "port": 5432
}

API_KEY = os.getenv("OPENWEATHER_API_KEY")

CITY = os.getenv("CITY", "Hanoi")
CONNECTION_STRING = (
    f"postgresql://{POSTGRES['user']}:{POSTGRES['password']}"
    f"@{POSTGRES['host']}:{POSTGRES['port']}"
    f"/{POSTGRES['database']}"
)