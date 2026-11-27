
import pandas as pd
import sqlite3

# Connect to the database
conn = sqlite3.connect("data/retail_inventory.db")

# Read monthly demand SQL query
with open("sql/monthly_demand.sql", "r") as file:
    query = file.read()

# Execute SQL query
df = pd.read_sql_query(query, conn)

# Display results
print("\nMonthly Demand Analysis:")
print(df.head(20).to_string(index=False))

print("\nTotal records:", len(df))
print("Unique products:", df["StockCode"].nunique())
print("Unique months:", df["Month"].nunique())

# Save results
df.to_csv("data/monthly_demand.csv", index=False)

print("\nMonthly demand analysis completed successfully!")
print("Results saved to data/monthly_demand.csv")

conn.close()
