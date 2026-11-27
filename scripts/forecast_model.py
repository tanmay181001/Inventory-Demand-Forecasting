
import pandas as pd
import numpy as np

df = pd.read_csv(
    "data/monthly_demand.csv",
    dtype={"StockCode": str}
)

comparison = pd.read_csv(
    "data/model_comparison.csv",
    dtype={"StockCode": str}
)

df["Month"] = pd.to_datetime(df["Month"])
df = df[df["Month"] < df["Month"].max()].copy()

months = pd.date_range(
    df["Month"].min(),
    df["Month"].max(),
    freq="MS"
)

results = []

for code in comparison["StockCode"]:

    group = df[df["StockCode"] == code]
    group = group.sort_values("Month")

    demand = (
        group.groupby("Month")["MonthlyDemand"]
        .sum()
        .reindex(months, fill_value=0)
    )

    predictions = demand.shift(1).rolling(3).mean()

    actual = demand.iloc[-3:]
    predicted = predictions.iloc[-3:]

    mae = np.mean(abs(actual - predicted))

    forecast = demand.iloc[-3:].mean()

    results.append({
        "StockCode": code,
        "ProductName": group["ProductName"].iloc[-1],
        "AverageMonthlyDemand": round(demand.mean(), 2),
        "ForecastMonth": months[-1] + pd.offsets.MonthBegin(1),
        "ForecastedDemand": int(np.ceil(forecast)),
        "MAE": round(mae, 2)
    })

forecast_df = pd.DataFrame(results)

forecast_df = forecast_df.sort_values(
    "ForecastedDemand",
    ascending=False
)

forecast_df.to_csv(
    "data/demand_forecast.csv",
    index=False
)

print("\nDemand Forecast Results:")
print(forecast_df.to_string(index=False))

print("\nProducts forecasted:", len(forecast_df))
print("Average MAE:", round(forecast_df["MAE"].mean(), 2))
print("\nDemand forecasting completed successfully!")
