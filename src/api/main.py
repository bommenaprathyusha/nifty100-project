from fastapi import FastAPI
from src.api.database import run_query
import pandas as pd
from pathlib import Path

app = FastAPI(
    title="Nifty100 Financial Intelligence API",
    version="1.0"
)


@app.get("/")
def home():
    return {"message": "Nifty100 API Running"}


@app.get("/health")
def health():
    return {"status": "healthy"}


# ---------------- Companies ----------------

@app.get("/companies")
def companies():
    query = "SELECT * FROM companies ORDER BY company_name"
    df = run_query(query)
    return df.fillna("").to_dict(orient="records")


# ---------------- Financial Ratios ----------------

@app.get("/financial_ratios")
def financial_ratios():
    df = run_query("SELECT * FROM financial_ratios")
    return df.fillna("").to_dict(orient="records")


@app.get("/top_roe")
def top_roe():
    df = run_query("""
    SELECT *
    FROM financial_ratios
    ORDER BY return_on_equity_pct DESC
    LIMIT 10
    """)
    return df.fillna("").to_dict(orient="records")


@app.get("/screener")
def screener():
    df = run_query("SELECT * FROM financial_ratios")
    return df.fillna("").to_dict(orient="records")


# ---------------- Financial Statements ----------------

@app.get("/profitandloss")
def profitandloss(company_id: str = None):
    q = f"SELECT * FROM profitandloss WHERE company_id='{company_id}'" if company_id else "SELECT * FROM profitandloss"
    return run_query(q).fillna("").to_dict(orient="records")


@app.get("/balancesheet")
def balancesheet(company_id: str = None):
    q = f"SELECT * FROM balancesheet WHERE company_id='{company_id}'" if company_id else "SELECT * FROM balancesheet"
    return run_query(q).fillna("").to_dict(orient="records")


@app.get("/cashflow")
def cashflow(company_id: str = None):
    q = f"SELECT * FROM cashflow WHERE company_id='{company_id}'" if company_id else "SELECT * FROM cashflow"
    return run_query(q).fillna("").to_dict(orient="records")


@app.get("/prosandcons")
def prosandcons(company_id: str = None):
    q = f"SELECT * FROM prosandcons WHERE company_id='{company_id}'" if company_id else "SELECT * FROM prosandcons"
    return run_query(q).fillna("").to_dict(orient="records")


@app.get("/analysis")
def analysis(company_id: str = None):
    q = f"SELECT * FROM analysis WHERE company_id='{company_id}'" if company_id else "SELECT * FROM analysis"
    return run_query(q).fillna("").to_dict(orient="records")


# ---------------- Market Cap & Peers & Sectors ----------------

@app.get("/market_cap")
def market_cap():
    return run_query("SELECT * FROM market_cap").fillna("").to_dict(orient="records")


@app.get("/peer_groups")
def peer_groups():
    return run_query("SELECT * FROM peer_groups").fillna("").to_dict(orient="records")


@app.get("/sectors")
def sectors():
    return run_query("SELECT * FROM sectors").fillna("").to_dict(orient="records")


@app.get("/clusters")
def clusters():
    file = Path("output/cluster_labels.csv")
    if not file.exists():
        return []
    df = pd.read_csv(file)
    return df.fillna("").to_dict(orient="records")