import sqlite3
import pandas as pd

conn = sqlite3.connect("db/nifty100.db")

# Reload peer_groups
peer = pd.read_csv("data/processed/peer_groups.csv")
peer.to_sql(
    "peer_groups",
    conn,
    if_exists="replace",
    index=False
)
print("✓ Reloaded peer_groups")

# Reload market_cap
market = pd.read_csv("data/processed/market_cap.csv")
market.to_sql(
    "market_cap",
    conn,
    if_exists="replace",
    index=False
)
print("✓ Reloaded market_cap")

conn.close()

print("\nDatabase updated successfully.")