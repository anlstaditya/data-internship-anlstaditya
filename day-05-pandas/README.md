# Day 5: Pandas Basics

## Objective
Load a sales dataset in Google Colab/Python and inspect its structure, data types, missing values, and summary statistics using Pandas.

## Deliverables
- `Day05_Pandas_Basics.ipynb` — Google Colab notebook with dataset creation, inspection, and summary statistics.
- `sales_dataset.csv` — Sample sales dataset (20 rows, 7 columns: `Order_ID`, `Customer`, `City`, `Category`, `Quantity`, `Price`, `Discount`).

## Key Operations Covered
- Loading CSV data with `pd.read_csv()`
- Viewing records using `head(10)` and `tail(10)`
- Checking row/column counts via `shape` and column names
- Inspecting data types and memory usage with `dtypes` and `info()`
- Detecting missing values with `isnull().sum()`
- Generating descriptive statistics with `describe()`

## How to Run
1. Open `Day05_Pandas_Basics.ipynb` in Google Colab (or Jupyter/VS Code).
2. Run all cells to generate/read `sales_dataset.csv` and print the inspection outputs.
