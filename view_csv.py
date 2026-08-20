with open("data/processed/peer_groups.csv", "r", encoding="utf-8") as f:
    for i in range(5):
        print(f.readline().rstrip())

print("\n" + "=" * 60 + "\n")

with open("data/processed/market_cap.csv", "r", encoding="utf-8") as f:
    for i in range(5):
        print(f.readline().rstrip())