# Day 18: Time Series Analysis & Forecasting

## Objective
Analyze monthly sales time series data by computing rolling moving averages, decomposing trend and seasonality, and generating a simple 3-month baseline forecast.

## Deliverable
- `Day18_Time_Series_Analysis.ipynb` — Google Colab notebook with time series smoothing, seasonal decomposition plots, and baseline forecasting.

## Key Steps Covered
1. **Time Series Construction** — Created a 24-month sales dataset indexed by `Date`.
2. **Moving Averages** — Computed 3-month and 6-month rolling means to smooth short-term fluctuations.
3. **Seasonal Decomposition** — Used `seasonal_decompose` (additive model) to separate Trend, Seasonal, and Residual components.
4. **Baseline Forecast** — Projected sales for the next 3 months using the recent average and mean monthly growth.

## Tools & Libraries Used
- Python 3
- NumPy, Pandas, Matplotlib
- Statsmodels (`tsa.seasonal`)
- Google Colab
