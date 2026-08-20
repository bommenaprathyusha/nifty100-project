from src.dashboard.utils.api import *

print("=" * 50)
print("DAY 22 DASHBOARD TEST")
print("=" * 50)

companies = safe_dataframe(get_companies())
print("\nCompanies Table")
print(companies.head())

market = safe_dataframe(get_market_cap())
print("\nMarket Cap Table")
print(market.head())

peers = safe_dataframe(get_peer_groups())
print("\nPeer Groups")
print(peers.head())

sectors = safe_dataframe(get_sectors())
print("\nSectors")
print(sectors.head())

print("\nDay 22 Test Passed Successfully")