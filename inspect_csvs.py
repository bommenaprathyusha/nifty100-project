import pandas as pd
from pathlib import Path

DATA = Path("data/processed")

files = [
    "analysis.csv",
    "balancesheet.csv",
    "cashflow.csv",
    "companies.csv",
    "documents.csv",
    "financial_ratios.csv",
    "market_cap.csv",
    "peer_groups.csv",
    "profitandloss.csv",
    "prosandcons.csv",
    "sectors.csv",
    "stock_prices.csv"
]

for f in files:
    print("=" * 80)
    print(f)

    df = pd.read_csv(DATA / f, nrows=3, header=None)
    print("Columns:", len(df.columns))
    print(df.head())