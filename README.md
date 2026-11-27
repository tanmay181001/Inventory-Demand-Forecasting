# Inventory Demand Forecasting & Optimization

## Project Overview

An end-to-end retail analytics project designed to forecast product demand, evaluate forecasting models, and generate inventory replenishment recommendations using Python, SQL, and Power BI.

## Business Objectives

- Analyze historical retail sales and demand patterns.
- Identify high-demand products.
- Compare demand forecasting models.
- Calculate safety stock and reorder points.
- Support data-driven inventory planning decisions.

## Tools & Technologies

- Python
- Pandas and NumPy
- SQL and SQLite
- Power BI
- DAX
- GitHub

## Key Business Metrics

| Metric | Result |
|---|---:|
| Total Revenue | 10.27 Million |
| Total Units Sold | 6 Million |
| Total Orders | 21,000 |
| Total Products | Approximately 4,000 |
| Products Forecasted | 20 |
| Forecasted Demand | 61,345 units |
| Total Safety Stock | Approximately 43,000 |
| Total Reorder Point | Approximately 72,000 |

## Forecasting Model Comparison

| Model | Mean Absolute Error |
|---|---:|
| Naive Forecasting | 1,279.75 |
| Moving Average | 1,137.13 |
| Exponential Smoothing | 1,251.04 |

The three-month moving average model achieved the lowest MAE, reducing forecasting error by approximately 11.14% compared with the naive baseline.

## Inventory Optimization

Inventory recommendations were generated using:

- Forecasted monthly demand
- Estimated average daily demand
- Assumed 14-day supplier lead time
- Target service level of approximately 95%
- Estimated demand variability
- Safety stock
- Reorder points

## Power BI Dashboard
![Power BI Dashboard](dashboard/dashboard_preview.png)
The dashboard includes:

- Eight business KPI cards
- Forecasting model performance comparison
- Top 20 products by historical demand
- Monthly demand trends
- Forecasted product demand
- Inventory replenishment recommendations

## Dataset

Online Retail II historical transaction dataset.

Source: https://archive.ics.uci.edu/dataset/502/online+retail+ii
### Dataset Setup

1. Download the Online Retail II dataset from the source above.
2. Save it as `online_retail_II.xlsx` inside the `data/` folder.
3. Install the required Python libraries:

   pip install -r requirements.txt

4. Run the data cleaning script:

   python scripts/data_cleaning.py

## Business Recommendations

- Prioritize inventory availability for high-demand products.
- Monitor seasonal demand fluctuations.
- Use calculated reorder points to support replenishment planning.
- Review slow-moving products to avoid excess inventory.
- Update forecasts regularly as new sales data becomes available.

## Limitations

Inventory recommendations use assumed lead times and estimated daily demand variability. Actual inventory savings and stockout reductions have not been measured.

## Conclusion

This project demonstrates an integrated approach to retail analytics, demand forecasting, inventory planning, and business intelligence using Python, SQL, and Power BI.
