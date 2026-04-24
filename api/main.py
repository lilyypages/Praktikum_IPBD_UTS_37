from fastapi import FastAPI
import json
import os

app = FastAPI()

DATA_FILE = "D:/Praktikum-IPBD/scraper_wired/data/wired_all.json"  
# Helper function untuk load data
def load_data():
    if not os.path.exists(DATA_FILE):
        return {"message": "Data file tidak ditemukan"}
    
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

# Endpoint utama
@app.get("/")
def root():
    return {"message": "API Wired Articles aktif"}

# Endpoint sesuai soal
@app.get("/articles")
def get_articles():
    data = load_data()
    return {
        "total": len(data) if isinstance(data, list) else 0,
        "data": data
    }