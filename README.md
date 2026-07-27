# Weather Hanoi ETL Pipeline

## Overview

This project builds an automated ETL pipeline to collect historical weather data for Hanoi using the OpenWeather API. The pipeline transforms the data, stores it in PostgreSQL, schedules daily execution with Apache Airflow, and visualizes the results in Apache Superset.

---

## Architecture

```
OpenWeather API
        │
        ▼
   Extract (Python)
        │
        ▼
 Transform (Pandas)
        │
        ▼
 Load (PostgreSQL)
        │
        ▼
 Apache Airflow
        │
        ▼
 Apache Superset
```

---

## Tech Stack

- Python
- Pandas
- PostgreSQL
- Apache Airflow
- Apache Superset
- Docker & Docker Compose

---

## Project Structure

```
weather_hanoi_pipeline/
│
├── airflow/
│   └── dags/
│       └── weather_dag.py
│
├── src/
│   ├── config.py
│   ├── extract.py
│   ├── transform.py
│   ├── load.py
│   ├── main.py
│   └── __init__.py
│
├── sql/
│   └── create_table.sql
│
├── docker-compose.yml
├── Dockerfile
├── requirements.txt
├── .env
└── README.md
```

---

## Features

- Fetch historical weather data
- Transform JSON data into tabular format
- Upsert records into PostgreSQL
- Schedule ETL automatically using Airflow


---

## Database

Table:

```
weather_daily
```

Example columns:

- date
- temperature_max
- temperature_min
- temperature_avg
- precipitation_sum
- wind_speed_max

---

## Run Project

Clone repository

```bash
git clone <repository_url>
cd weather_hanoi_pipeline
```

Start containers

```bash
docker compose up -d
```

Airflow

```
http://localhost:8080
```

Superset

```
http://localhost:8088
```

---

## Dashboard


<img width="1900" height="874" alt="image" src="https://github.com/user-attachments/assets/25b8403a-b1ce-4094-b662-eaf9d7bd6335" />

---

## Future Improvements

- Add weather forecast
- Add data quality checks
- Export reports automatically
- CI/CD pipeline
- Deploy to cloud

---

## Author

Nguyenphu Nguyen
