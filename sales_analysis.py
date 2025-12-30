# sales_analysis.py
# Week 3 Project: Sales Data Analysis
# This program analyzes sales data using pandas

import pandas as pd


# -------------------------------
# Step 1: Load the dataset
# -------------------------------
sales_df = pd.read_csv("/Users/namankhari/DS WEEK 3/sales_data.csv")



# -------------------------------
# Step 2: Explore the dataset
# -------------------------------
print("DATASET OVERVIEW")
print("----------------")
print(f"Rows and Columns: {sales_df.shape}")
print("\nColumn Information:")
print(sales_df.info())
print("\nFirst 5 Rows:")
print(sales_df.head())


# -------------------------------
# Step 3: Data Cleaning
# -------------------------------
sales_df.fillna(0, inplace=True)
sales_df.drop_duplicates(inplace=True)


# -------------------------------
# Step 4: Calculate Metrics for ALL numeric columns
# -------------------------------
numeric_columns = sales_df.select_dtypes(include="number").columns

print("\nNUMERIC METRICS SUMMARY")
print("-----------------------")

for column in numeric_columns:
    print(f"\nColumn: {column}")
    print(f"Total: {sales_df[column].sum():,.2f}")
    print(f"Average: {sales_df[column].mean():,.2f}")
    print(f"Maximum: {sales_df[column].max():,.2f}")
    print(f"Minimum: {sales_df[column].min():,.2f}")


# -------------------------------
# Step 5: Best-Selling Product
# -------------------------------
best_selling_product = (
    sales_df.groupby("Product")["Total_Sales"]
    .sum()
    .idxmax()
)

print("\nBEST-SELLING PRODUCT")
print("--------------------")
print(f"Best-Selling Product: {best_selling_product}")
