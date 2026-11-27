
import pandas as pd
import sqlite3

print("Loading cleaned retail data...")

df = pd.read_csv(
    "data/cleaned_retail_sales.csv",
    dtype={"StockCode": str, "Invoice": str}
)

# Create SQLite database
conn = sqlite3.connect("data/retail_inventory.db")

# Import cleaned data into SQL table
df.to_sql(
    "retail_sales",
    conn,
    if_exists="replace",
    index=False
)

# Verify imported records
result = pd.read_sql_query(
    "SELECT COUNT(*) AS total_records FROM retail_sales",
    conn
)

print(result)
print("SQL database created successfully!")

conn.close()
