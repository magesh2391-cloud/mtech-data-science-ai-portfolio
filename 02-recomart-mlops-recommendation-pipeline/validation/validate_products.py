import json
from pathlib import Path
import pandas as pd

RAW_DIR = Path("data/raw/products")

latest_file = sorted(RAW_DIR.glob("*.json"))[-1]

with open(latest_file) as f:
    products = json.load(f)

df = pd.DataFrame(products)

print("\nPRODUCT DATA QUALITY\n")

print("Rows :", len(df))
print("Columns :", len(df.columns))
print("Missing Values :", df.isnull().sum().sum())

missing_price = (df["price"] <= 0).sum()

print("Invalid Price :", missing_price)