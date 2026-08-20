import sqlite3
import pandas as pd
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
DB = ROOT / "db" / "nifty100.db"

def run_query(query):
    conn = sqlite3.connect(DB)
    df = pd.read_sql_query(query, conn)
    conn.close()
    return df