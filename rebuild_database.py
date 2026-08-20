import sqlite3
from pathlib import Path
import pandas as pd

# ============================
# Paths
# ============================

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data" / "processed"
DB = ROOT / "db" / "nifty100.db"

print("Using database:", DB)

conn = sqlite3.connect(DB)

# ============================
# COMPANIES
# ============================

print("\nImporting companies...")

companies = pd.read_csv(DATA / "companies.csv")

# Normalize IDs
companies["id"] = companies["id"].astype(str).str.upper().str.strip()

companies.to_sql(
    "companies",
    conn,
    if_exists="replace",
    index=False
)

print(f"Imported {len(companies)} rows")

# ============================
# FINANCIAL RATIOS
# ============================

print("\nImporting financial_ratios...")

ratios = pd.read_csv(
    DATA / "financial_ratios.csv",
    header=None
)

ratios.columns = [
    "id",
    "company_id",
    "period",
    "net_profit_margin_pct",
    "operating_profit_margin_pct",
    "return_on_equity_pct",
    "debt_to_equity",
    "interest_coverage",
    "asset_turnover",
    "operating_cash_flow",
    "free_cash_flow",
    "current_ratio",
    "eps",
    "pe_ratio",
    "dividend_yield",
    "market_cap"
]

ratios["company_id"] = (
    ratios["company_id"]
    .astype(str)
    .str.upper()
    .str.strip()
)

ratios.to_sql(
    "financial_ratios",
    conn,
    if_exists="replace",
    index=False
)

print(f"Imported {len(ratios)} rows")

# ============================
# SECTORS
# ============================

print("\nImporting sectors...")

sectors = pd.read_csv(
    DATA / "sectors.csv",
    header=None
)

sectors.columns = [
    "id",
    "company_symbol",
    "sector",
    "industry",
    "weight",
    "market_cap_category"
]

sectors["company_symbol"] = (
    sectors["company_symbol"]
    .astype(str)
    .str.upper()
    .str.strip()
)

sectors.to_sql(
    "sectors",
    conn,
    if_exists="replace",
    index=False
)

print(f"Imported {len(sectors)} rows")

# ============================
# Done
# ============================

conn.commit()
conn.close()

print("\nDatabase rebuilt successfully!")