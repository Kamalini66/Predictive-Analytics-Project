
import pandas as pd
import os

# Load both sheets from Excel
file_path = "dataset/online_retail_II.xlsx"

excel = pd.ExcelFile(file_path)
print("Available sheets:", excel.sheet_names)

dataframes = []

for sheet in excel.sheet_names:
    temp = pd.read_excel(file_path, sheet_name=sheet)
    dataframes.append(temp)

df = pd.concat(dataframes, ignore_index=True)

print("\nOriginal Dataset Shape:", df.shape)

# Remove duplicate records
df = df.drop_duplicates()

# Remove missing product descriptions
df = df.dropna(subset=["Description"])

# Convert date column
df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

# Remove cancelled transactions
df = df[~df["Invoice"].astype(str).str.startswith("C")]

# Remove invalid quantities and prices
df = df[(df["Quantity"] > 0) & (df["Price"] > 0)]

# Calculate revenue
df["Revenue"] = df["Quantity"] * df["Price"]

# Save cleaned dataset
os.makedirs("outputs", exist_ok=True)

df.to_csv("outputs/cleaned_retail_data.csv", index=False)

# Monthly sales aggregation
df["Month"] = df["InvoiceDate"].dt.to_period("M")

monthly_sales = df.groupby("Month")["Revenue"].sum().reset_index()

monthly_sales["Month"] = monthly_sales["Month"].astype(str)

monthly_sales.to_csv("outputs/monthly_sales.csv", index=False)

print("\nCleaned Dataset Shape:", df.shape)
print("\nRemaining Missing Values:")
print(df.isnull().sum())

print("\nMonthly Sales:")
print(monthly_sales)

print("\nData cleaning completed successfully!")
