# Day 11: Exploratory Data Analysis (EDA) & Data Cleaning

## Objective
Clean a raw sales dataset by handling missing values, removing duplicate records, detecting outliers using the IQR method, engineering new revenue features, and generating business summary insights.

## Deliverables
- `Day11_EDA_and_Cleaning.ipynb` — Google Colab notebook containing all cleaning and EDA steps.
- `cleaned_sales_dataset.csv` — Final cleaned dataset exported after preprocessing.

## Key Steps Covered
1. **Duplicate Removal** — Identified and dropped duplicate orders using `drop_duplicates()`.
2. **Missing Value Imputation** — Filled missing `City` values with `"Unknown"` and missing `Discount` values with the median.
3. **Feature Engineering** — Added `Total_Amount` and `Net_Revenue` columns.
4. **Outlier Detection** — Used the Interquartile Range (`IQR`) method to flag extreme product prices.
5. **EDA Summaries** — Aggregated net revenue by `City` and average order value by `Category`.

## Tools & Libraries Used
- Python 3
- Pandas & NumPy
- Google Colab
