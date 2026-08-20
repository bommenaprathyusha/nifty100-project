import pandas as pd
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data" / "processed"

df = pd.read_csv(DATA / "financial_ratios.csv", header=None)

print("=" * 60)
print("Shape:", df.shape)
print("=" * 60)

print("\nFirst Row:")
print(df.iloc[0].tolist())

print("\nFirst 5 Rows:")
print(df.head())