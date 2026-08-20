import sqlite3
import pandas as pd
from pathlib import Path

DB = Path("db") / "nifty100.db"

conn = sqlite3.connect(DB)

tables = [
    "companies",
    "financial_ratios",
    "sectors",
    "market_cap",
    "peer_groups",
    "balancesheet",
    "cashflow",
    "profitandloss",
    "analysis",
    "documents",
    "prosandcons",
    "stock_prices"
]

for table in tables:
    print("\n" + "=" * 70)
    print(table)

    try:
        df = pd.read_sql(f"SELECT * FROM {table} LIMIT 5", conn)
        print(df)
    except Exception as e:
        print(e)

conn.close()

