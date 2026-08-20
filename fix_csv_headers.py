import pandas as pd

# -------------------------------
# Fix peer_groups.csv
# -------------------------------
peer_cols = [
    "id",
    "peer_group_name",
    "company_symbol",
    "is_primary"
]

peer = pd.read_csv(
    "data/processed/peer_groups.csv",
    header=None,
    names=peer_cols
)

peer.to_csv(
    "data/processed/peer_groups.csv",
    index=False
)

print("✓ Fixed peer_groups.csv")

# -------------------------------
# Fix market_cap.csv
# -------------------------------
market_cols = [
    "id",
    "company_symbol",
    "year",
    "market_cap",
    "enterprise_value",
    "pe_ratio",
    "pb_ratio",
    "roe",
    "dividend_yield"
]

market = pd.read_csv(
    "data/processed/market_cap.csv",
    header=None,
    names=market_cols
)

market.to_csv(
    "data/processed/market_cap.csv",
    index=False
)

print("✓ Fixed market_cap.csv")