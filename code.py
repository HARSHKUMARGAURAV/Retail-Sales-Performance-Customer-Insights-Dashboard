import pandas as pd
import numpy as np

# 1. Importing dataset
df = pd.read_csv("/content/Superstore_Final_Project_Dataset.csv")

# 2. Data Inspection
print(df.head())
print(df.shape)
print(df.info())
print(f"Duplicates: {df.duplicated().sum()}")
print(f"Missing Values:\n{df.isnull().sum()}")

# 3. Data Cleaning
df = df.drop_duplicates()
df['Order Date'] = pd.to_datetime(df['Order Date'])
df['Ship Date'] = pd.to_datetime(df['Ship Date'])

# 4. Feature Engineering
# Profit Margin Calculation
df['profit_margine'] = df['Profit'] / df['Sales']

# Order Processing Time (Days)
df['Processing_Time'] = (df['Ship Date'] - df['Order Date']).dt.days

# Time-based Feature Extraction
df['year'] = df['Order Date'].dt.year
df['month'] = df['Order Date'].dt.month
df['quarter'] = df['Order Date'].dt.quarter

# 5. Exploratory Data Analysis (EDA)
print("\nSales by Year:\n", df.groupby('year')['Sales'].sum())
print("\nSales by Month:\n", df.groupby('month')['Sales'].sum())
print("\nSales by Quarter:\n", df.groupby('quarter')['Sales'].sum())
print("\nSales by Category:\n", df.groupby('Category')['Sales'].sum())
print("\nAverage Profit by Discount:\n", df.groupby('Discount')['Profit'].mean())

# 6. Exporting Cleaned Data
df.to_csv("Cleaned_Superstore.csv", index=False)
print("\nSuccess: Cleaned_Superstore.csv has been created.")
