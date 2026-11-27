
import pandas as pd
import numpy as np

df = pd.read_csv(
    "data/monthly_demand.csv",
    dtype={"StockCode": str}
)

df["Month"] = pd.to_datetime(df["Month"])

codes = df["StockCode"].str.upper()

excluded = [
    "POST", "DOT", "M", "S", "D",
    "BANK CHARGES", "AMAZONFEE", "CRUK"
]

df = df[
    ~codes.isin(excluded)
    & ~codes.str.startswith(("GIFT_", "TEST"))
].copy()

df = df[df["Month"] < df["Month"].max()]

months = pd.date_range(
    df["Month"].min(),
    df["Month"].max(),
    freq="MS"
)

# Select products using training data only
training = df[df["Month"] < months[-3]]

top_products = (
    training.groupby("StockCode")["MonthlyDemand"]
    .sum()
    .nlargest(20)
    .index
)

results = []

for code in top_products:

    group = df[df["StockCode"] == code]

    demand = (
        group.groupby("Month")["MonthlyDemand"]
        .sum()
        .reindex(months, fill_value=0)
    )

    actual = demand.iloc[-3:]

    naive = demand.shift(1).iloc[-3:]

    moving_avg = (
        demand.shift(1).rolling(3).mean().iloc[-3:]
    )

    exponential = (
        demand.ewm(alpha=0.3, adjust=False)
        .mean().shift(1).iloc[-3:]
    )

    results.append({
        "StockCode": code,
        "Naive_MAE": np.mean(abs(actual - naive)),
        "Moving_Average_MAE": np.mean(abs(actual - moving_avg)),
        "Exponential_MAE": np.mean(abs(actual - exponential))
    })

comparison = pd.DataFrame(results)

scores = comparison.drop(columns="StockCode").mean()

print("\nModel Comparison:")
print(scores.round(2))

print("\nBest Model:", scores.idxmin())

comparison.to_csv(
    "data/model_comparison.csv",
    index=False
)

print("\nModel comparison completed successfully!")
