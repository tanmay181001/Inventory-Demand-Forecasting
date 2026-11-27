
import pandas as pd

# Load monthly demand data
df = pd.read_csv(
    "data/monthly_demand.csv",
    dtype={"StockCode": str}
)

# Convert month into datetime
df["Month"] = pd.to_datetime(df["Month"])

# Sort historical demand
df = df.sort_values(["StockCode", "Month"])

print("\nForecasting Dataset:")
print(df.head(10).to_string(index=False))

print("\nStarting month:", df["Month"].min())
print("Ending month:", df["Month"].max())

# Check monthly demand
print("\nTotal Demand by Month:")
print(df.groupby("Month")["MonthlyDemand"].sum())

# Check product codes that may not be merchandise
print("\nPotential Non-Merchandise Codes:")
print(
    df.loc[
        ~df["StockCode"].str.match(r"^\d", na=False),
        ["StockCode", "ProductName"]
    ].drop_duplicates().to_string(index=False)
)

print("\nForecasting data inspection completed!")

# Exclude non-merchandise stock codes
excluded_codes = ["POST", "DOT", "M", "S", "D", "BANK CHARGES", "AMAZONFEE", "CRUK"]

codes = df["StockCode"].str.upper()

df = df[
    ~codes.isin(excluded_codes)
    & ~codes.str.startswith(("GIFT_", "TEST"))
].copy()

# Exclude the potentially incomplete final month
df = df[df["Month"] < df["Month"].max()].copy()

# Select the top 20 products by historical demand
top_products = (
    df.groupby("StockCode")["MonthlyDemand"]
    .sum()
    .nlargest(20)
    .index
)

forecast_data = df[
    df["StockCode"].isin(top_products)
].copy()

# Save forecasting dataset
forecast_data.to_csv(
    "data/forecast_ready.csv",
    index=False
)

print("\nForecasting data prepared successfully!")
print("Selected products:", forecast_data["StockCode"].nunique())
print("Historical months:", forecast_data["Month"].nunique())
print("Total records:", len(forecast_data))
print("Saved to data/forecast_ready.csv")
