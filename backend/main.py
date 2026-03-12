from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import pandas as pd
import pathlib

app = FastAPI()

BASE = pathlib.Path(__file__).parent.parent
DATA = BASE / "data/processed"

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

def load(name):
    path = DATA / name
    if not path.exists():
        raise HTTPException(status_code=404, detail="File not found")
    return pd.read_csv(path).to_dict(orient="records")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/api/revenue")
def revenue():
    return load("monthly_revenue.csv")


@app.get("/api/top-customers")
def customers():
    return load("top_customers.csv")


@app.get("/api/categories")
def categories():
    return load("category_performance.csv")


@app.get("/api/regions")
def regions():
    return load("regional_analysis.csv")