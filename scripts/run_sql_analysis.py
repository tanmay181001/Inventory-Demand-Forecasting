
import pandas as pd
import sqlite3

# Connect to the database
conn = sqlite3.connect("data/retail_inventory.db")

# Read the SQL query
with open("sql/product_analysis.sql", "r") as file:
    query = file.read()

# Execute the SQL query
df = pd.read_sql_query(query, conn)

# Display the results
print("\nTop 20 Products by Demand:")
print(df.to_string(index=False))

# Save results for Power BI
df.to_csv("data/top_products.csv", index=False)

print("\nSQL analysis completed successfully!")
print("Results saved to data/top_products.csv")

conn.close()
