
import pandas as pd
import numpy as np
import math

df = pd.read_csv(
    "data/monthly_demand.csv",
    dtype={"StockCode": str}
)

forecasts = pd.read_csv(
    "data/demand_forecast.csv",
    dtype={"StockCode": str}
)

df["Month"] = pd.to_datetime(df["Month"])
df = df[df["Month"] < df["Month"].max()].copy()

months = pd.date_range(
    df["Month"].min(),
    df["Month"].max(),
    freq="MS"
)

# Assumed inventory planning parameters
lead_time = 14
service_factor = 1.65

results = []

for _, row in forecasts.iterrows():

    code = row["StockCode"]

    group = df[df["StockCode"] == code]

    demand = (
        group.groupby("Month")["MonthlyDemand"]
        .sum()
        .reindex(months, fill_value=0)
    )

    forecast = int(row["ForecastedDemand"])

    daily_demand = forecast / 30

    # Approximate daily demand variability
    daily_std = demand.std() / np.sqrt(30)

    safety_stock = math.ceil(
        service_factor * daily_std * np.sqrt(lead_time)
    )

    reorder_point = math.ceil(
        daily_demand * lead_time + safety_stock
    )

    results.append({
        "StockCode": code,
        "ProductName": row["ProductName"],
        "ForecastMonth": row["ForecastMonth"],
        "ForecastedDemand": forecast,
        "AverageDailyDemand": round(daily_demand, 2),
        "LeadTimeDays": lead_time,
        "SafetyStock": safety_stock,
        "ReorderPoint": reorder_point
    })

inventory = pd.DataFrame(results)

inventory = inventory.sort_values(
    "ForecastedDemand",
    ascending=False
)

inventory.to_csv(
    "data/inventory_recommendations.csv",
    index=False
)

print(inventory.to_string(index=False))
print("\nProducts analyzed:", len(inventory))
print("\nInventory optimization completed successfully!")
