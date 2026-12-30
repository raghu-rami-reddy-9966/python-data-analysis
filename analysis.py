"""Pandas basics: analyze a small sales dataset.

Create sales.csv first (see README for example data), then run:
    python analysis.py
"""

import pandas as pd

# Load the CSV file into a DataFrame
df = pd.read_csv("sales.csv")

print("First 5 rows:")
print(df.head())

print("\nSummary statistics:")
print(df.describe())

# Create a calculated column
df["total"] = df["quantity"] * df["price"]

print("\nTotal sales:", df["total"].sum())

print("\nSales by product:")
print(df.groupby("product")["total"].sum().sort_values(ascending=False))
