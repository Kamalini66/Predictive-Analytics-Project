print("Predictive Analytics Project Started!")

import pandas as pd

file_path = "dataset/online_retail_II.xlsx"

df = pd.read_excel(file_path)

print("\nDataset Loaded Successfully!")
print("\nFirst 5 Rows:")
print(df.head())

print("\nDataset Shape:")
print(df.shape)

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Records:")
print(df.duplicated().sum())