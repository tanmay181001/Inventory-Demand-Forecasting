
print("Starting Inventory Demand Forecasting Project 3")

import pandas as pd

# Load the retail dataset
file_path = "data/online_retail_II.xlsx"

# Display available worksheets
excel_file = pd.ExcelFile(file_path)
print("Worksheets:", excel_file.sheet_names)

# Read the first worksheet
df = pd.read_excel(file_path, sheet_name=0)

# Show dataset information
print("\nDataset shape:", df.shape)
print("\nFirst five rows:")
print(df.head())

print("\nColumn names:")
print(df.columns.tolist())

print("\nMissing values:")
print(df.isnull().sum())

# Clean the retail transactions
print("\nStarting data cleaning...")

rows_before = len(df)

# Remove rows without a product description
df = df.dropna(subset=["Description"])

# Remove cancelled invoices
df = df[~df["Invoice"].astype(str).str.upper().str.startswith("C")]

# Keep positive sales quantities and prices
df = df[(df["Quantity"] > 0) & (df["Price"] > 0)]

# Remove exact duplicate transactions
df = df.drop_duplicates()

# Create total sales revenue
df["Revenue"] = df["Quantity"] * df["Price"]

# Convert invoice date to datetime
df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

# Save the cleaned dataset
df.to_csv("data/cleaned_retail_sales.csv", index=False)

print("\nOriginal rows:", rows_before)
print("Cleaned rows:", len(df))
print("Removed rows:", rows_before - len(df))
print("Cleaned dataset saved successfully!")
