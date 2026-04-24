# Praktikum IPBD UTS - Data Pipeline Wired

## Identitas

Nama: Talitha Sukma Mahardika
NIM: L0224037

## Deskripsi

Project ini merupakan implementasi data pipeline yang meliputi proses scraping data dari Wired.com menggunakan Selenium, penyimpanan ke JSON/CSV, penyediaan API menggunakan FastAPI, orkestrasi menggunakan Apache Airflow, serta penyimpanan ke database PostgreSQL.

## Tools yang Digunakan

* Python
* Selenium
* FastAPI
* Apache Airflow (Docker)
* PostgreSQL

## Alur Pipeline

1. Scraping data artikel Wired (≥50 data)
2. Menyimpan data ke JSON/CSV
3. Menyediakan API endpoint `/articles`
4. Airflow DAG mengambil data dari API
5. Data dimasukkan ke PostgreSQL
6. Analisis menggunakan SQL Query

## Cara Menjalankan

1. Jalankan API (FastAPI)
2. Jalankan Docker Airflow
3. Trigger DAG `wired_data_pipeline`
4. Cek hasil di database PostgreSQL

## Output

* File JSON & CSV hasil scraping
* Data tersimpan di PostgreSQL
* Hasil query untuk analisis
