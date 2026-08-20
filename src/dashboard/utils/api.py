import requests
import pandas as pd
from pathlib import Path

BASE_URL = "http://127.0.0.1:8000"


def db_fallback(endpoint):
    """Fallback to direct SQLite query if API server is not available."""
    try:
        try:
            from utils.db import run_query
        except ImportError:
            from src.dashboard.utils.db import run_query
        
        ep_name = endpoint.split('?')[0].lstrip('/')
        
        if ep_name == "companies":
            query = "SELECT * FROM companies ORDER BY company_name"
            return run_query(query).fillna("").to_dict(orient="records")
        elif ep_name in ["financial_ratios", "screener", "top_roe"]:
            if ep_name == "top_roe":
                q = "SELECT * FROM financial_ratios ORDER BY return_on_equity_pct DESC LIMIT 10"
            else:
                q = "SELECT * FROM financial_ratios"
            return run_query(q).fillna("").to_dict(orient="records")
        elif ep_name in ["profitandloss", "balancesheet", "cashflow", "prosandcons", "analysis", "market_cap", "peer_groups", "sectors"]:
            return run_query(f"SELECT * FROM {ep_name}").fillna("").to_dict(orient="records")
        elif ep_name == "clusters":
            file = Path("output/cluster_labels.csv")
            if file.exists():
                return pd.read_csv(file).fillna("").to_dict(orient="records")
            return []
        elif ep_name == "health":
            return {"status": "healthy (db fallback)"}
    except Exception as db_err:
        print(f"DB Fallback Error ({endpoint}) -> {db_err}")
    return []


def api_get(endpoint):
    endpoint = endpoint.lstrip("/")
    url = f"{BASE_URL}/{endpoint}"
    try:
        response = requests.get(url, timeout=2)
        response.raise_for_status()
        return response.json()
    except Exception:
        return db_fallback(endpoint)


def safe_dataframe(data):
    if data is None:
        return pd.DataFrame()
    if isinstance(data, pd.DataFrame):
        return data
    return pd.DataFrame(data)


def get_companies():
    return api_get("companies")


def get_financial_ratios():
    return api_get("financial_ratios")


def get_market_cap():
    return api_get("market_cap")


def get_peer_groups():
    return api_get("peer_groups")


def get_sectors():
    return api_get("sectors")


def get_clusters():
    return api_get("clusters")


def get_top_roe():
    return api_get("top_roe")


def get_profitandloss(company_id=None):
    ep = f"profitandloss?company_id={company_id}" if company_id else "profitandloss"
    return api_get(ep)


def get_balancesheet(company_id=None):
    ep = f"balancesheet?company_id={company_id}" if company_id else "balancesheet"
    return api_get(ep)


def get_cashflow(company_id=None):
    ep = f"cashflow?company_id={company_id}" if company_id else "cashflow"
    return api_get(ep)


def get_prosandcons(company_id=None):
    ep = f"prosandcons?company_id={company_id}" if company_id else "prosandcons"
    return api_get(ep)


def get_analysis(company_id=None):
    ep = f"analysis?company_id={company_id}" if company_id else "analysis"
    return api_get(ep)


def health_check():
    return api_get("health")