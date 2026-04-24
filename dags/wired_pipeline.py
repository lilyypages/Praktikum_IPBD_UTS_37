from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime
import requests
import psycopg2
import logging

API_URL = "http://host.docker.internal:8000/articles"

def fetch_from_api():
    logging.info(f"Mengambil data dari {API_URL}")
    response = requests.get(API_URL)
    response.raise_for_status()
    data = response.json().get("data", [])
    if not data:
        raise ValueError("Data API kosong!")
    return data

import json

def transform_data(ti):
    data = ti.xcom_pull(task_ids='fetch_api')

    cleaned = []

    for d in data:
        # 🔥 HANDLE kalau d masih string
        if isinstance(d, str):
            try:
                import json
                d = json.loads(d)
            except:
                continue  # skip kalau rusak

        scraped_at = d.get("scraped_at")

        if not scraped_at:
            scraped_at = datetime.now().strftime('%Y-%m-%d %H:%M:%S')

        cleaned.append({
            "title": d.get("title"),
            "url": d.get("url"),
            "description": d.get("description"),
            "author": d.get("author"),
            "scraped_at": scraped_at
        })

    return cleaned

def load_to_db(ti):
    data = ti.xcom_pull(task_ids='transform_data')

    conn = psycopg2.connect(
        host="postgres",
        database="airflow",   
        user="airflow",
        password="airflow"
    )

    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS wired_articles (
        id SERIAL PRIMARY KEY,
        title TEXT,
        url TEXT,
        description TEXT,
        author TEXT,
        scraped_at TIMESTAMP
    );
    """)

    cursor.execute("DELETE FROM wired_articles;")
    cursor.execute("ALTER SEQUENCE wired_articles_id_seq RESTART WITH 1;")

    for d in data:
        cursor.execute("""
        INSERT INTO wired_articles (title, url, description, author, scraped_at)
        VALUES (%s, %s, %s, %s, %s)
        """, (
            d["title"],
            d["url"],
            d["description"],
            d["author"],
            d["scraped_at"]
        ))

    conn.commit()
    cursor.close()
    conn.close()
    logging.info("Load data ke Postgres Berhasil!")

with DAG(
    'wired_data_pipeline',
    start_date=datetime(2026, 4, 23),
    schedule=None,
    catchup=False
) as dag:

    fetch_api = PythonOperator(
        task_id='fetch_api',
        python_callable=fetch_from_api
    )

    transform = PythonOperator(
        task_id='transform_data',
        python_callable=transform_data
    )

    load = PythonOperator(
        task_id='load_to_postgres',
        python_callable=load_to_db
    )

    fetch_api >> transform >> load