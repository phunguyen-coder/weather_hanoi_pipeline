from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime
from src.config import CONNECTION_STRING
from src.extract import fetch_weather
from src.transform import transform_weather
from src.load import load_weather_upsert



def extract_task(**context):

    data = fetch_weather()

    context["ti"].xcom_push(
        key="weather_data",
        value=data
    )


def transform_task(**context):

    data = context["ti"].xcom_pull(
        key="weather_data",
        task_ids="extract"
    )

    df = transform_weather(data)

    context["ti"].xcom_push(
        key="weather_df",
        value=df.to_dict(orient="records")
    )


def load_task(**context):

    data = context["ti"].xcom_pull(
        key="weather_df",
        task_ids="transform"
    )

    import pandas as pd

    df = pd.DataFrame(data)

    load_weather_upsert(
        df,
        CONNECTION_STRING
    )


with DAG(
    dag_id="weather_etl_daily",
    start_date=datetime(2026,7,1),
    schedule="@daily",
    catchup=False,
):

    extract = PythonOperator(
        task_id="extract",
        python_callable=extract_task
    )


    transform = PythonOperator(
        task_id="transform",
        python_callable=transform_task
    )


    load = PythonOperator(
        task_id="load",
        python_callable=load_task
    )


    extract >> transform >> load
