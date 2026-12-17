import pandas as pd
from pathlib import Path

from validation.utils import validation_summary

RAW_DIR = Path("data/raw/purchase")

latest_file = sorted(RAW_DIR.glob("*.csv"))[-1]

df = pd.read_csv(latest_file)

summary = validation_summary(df)

print("\nPURCHASE DATA QUALITY\n")

for k, v in summary.items():
    print(f"{k}: {v}")

negative_price = (df["price"] < 0).sum()

negative_quantity = (df["quantity"] <= 0).sum()

print(f"\nNegative Price Records : {negative_price}")
print(f"Invalid Quantity Records : {negative_quantity}")