# Python Data Analysis

## Goal

Learn pandas basics by analyzing a small sales dataset: loading a CSV, viewing rows, checking summary statistics, and grouping sales by product.

## Tools

- Python
- pandas
- matplotlib (for charts later)

## Example: sales.csv

```csv
product,quantity,price
Laptop,2,50000
Mouse,10,500
Keyboard,5,1500
Monitor,3,12000
Mouse,4,500
Laptop,1,50000
```

## Steps

1. Create `sales.csv` with the example data above.
2. Install pandas: `pip install pandas matplotlib`
3. Run the script: `python analysis.py`
4. Read the output: first rows, total sales, and sales by product.

## What I Learned

- `pd.read_csv()` loads CSV data into a DataFrame
- `df.head()` and `df.describe()` help explore data quickly
- Creating a calculated column: `df["total"] = df["quantity"] * df["price"]`
- `groupby()` summarizes data by category

## File

- `analysis.py` - pandas basics script
