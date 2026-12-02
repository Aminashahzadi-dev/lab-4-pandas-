"""CSC350 Lab 4: Pandas hands-on
Name:
Roll number:

Put sales.csv and sales_messy.csv in the SAME folder as this file.
Run after every task:  python lab4_pandas.py
Commit after every task (git add, git commit -m "Task N done").
"""
import numpy as np
import pandas as pd

print("pandas version:", pd.__version__)

# =====================================================================
# Task 1: Load and explore (2 marks)
# =====================================================================
print("\n=== Task 1 ===")
import pandas as pd

# Load sales.csv into DataFrame
df = pd.read_csv("sales.csv")

print("First 5 Rows:")
print(df.head())

# 1b: Print shape and column names
print("\nShape:")
print(df.shape)

print("\nColumn Names:")
print(df.columns.tolist())

# 1c: Print describe rounded to 1 decimal
print("\nDescribe:")
print(df.describe().round(1))

# 1d: Count different products
print("\nDifferent Products:")
print(df["product"].nunique())


# =====================================================================
# Task 2: Select, filter, sort (2.5 marks)
# =====================================================================
print("\n=== Task 2 ===")

# 2a: Print product and qty columns, first 3 rows
print("\n2a:")
print(df[["product", "qty"]].head(3))

# 2b: Print city of row with label 3
print("\n2b:")
print(df.loc[3, "city"])

# 2c: Print all orders from Lahore
print("\n2c:")
print(df[df["city"] == "Lahore"])

# 2d: Electronics orders with price above 1000
print("\n2d:")
print(df[(df["product"] == "Electronics") & (df["price"] > 1000)][["product", "city", "price"]])

# 2e: Print 3 orders with largest qty
print("\n2e:")
print(df.nlargest(3, "qty")[["product", "qty"]])


# =====================================================================
# Task 3: Analyse (3 marks)
# =====================================================================
print("\n=== Task 3 ===")
# 3a. Add a column "revenue" = qty * price. Print the total revenue.
# 3b. Print total revenue for each category.
# 3c. Print total revenue for each city, largest first.
# 3d. Print the top 3 products by total qty sold.
# 3e. Print the order_id, product and revenue of the biggest order.
#     Hint: idxmax() gives the row label; use it with loc.
# 3f. Add a column "size": "Big" if revenue is 3000 or more, else "Small".
#     Print how many Big and Small orders there are.
print("\n=== Task 3 ===")

# 3a: Add revenue column and print total revenue
df["revenue"] = df["qty"] * df["price"]

print("\n3a: Total Revenue:")
print(df["revenue"].sum())

# 3b: Print total revenue for each category
print("\n3b: Revenue by Category:")
print(df.groupby("category")["revenue"].sum())

# 3c: Print total revenue for each city, largest first
print("\n3c: Revenue by City:")
print(df.groupby("city")["revenue"].sum().sort_values(ascending=False))

# 3d: Print top 3 products by total qty sold
print("\n3d: Top 3 Products:")
print(df.groupby("product")["qty"].sum().nlargest(3))

# 3e: Print order_id, product and revenue of biggest order
print("\n3e: Biggest Order:")
idx = df["revenue"].idxmax()
print(df.loc[idx, ["order_id", "product", "revenue"]])

# 3f: Add size column and count Big and Small orders
df["size"] = df["revenue"].apply(lambda x: "Big" if x >= 3000 else "Small")

print("\n3f: Big and Small Orders:")
print(df["size"].value_counts())


# =====================================================================
# Task 4: Clean messy data (2.5 marks)
# =====================================================================
print("\n=== Task 4 ===")
# 4a. Read sales_messy.csv into m. Print how many values are missing
#     in each column.
# 4b. Remove duplicate rows.
# 4c. Fix the city names: remove extra spaces and use Title Case.
#     Hint: .str.strip().str.title()
# 4d. Convert qty to numbers; anything that is not a number becomes NaN.
# 4e. Fill missing prices with the MEDIAN price.
# 4f. Drop rows that still have missing values. Print m and its shape.
# 4g. Save the result as sales_clean.csv without the index.
print("\n=== Task 4 ===")

# 4a: Read sales_messy.csv
m = pd.read_csv("sales_messy.csv")

print("\n4a: Missing Values:")
print(m.isnull().sum())

# 4b: Remove duplicate rows
m = m.drop_duplicates()

# 4c: Fix city names
m["city"] = m["city"].str.strip().str.title()

# 4d: Convert qty to numbers
m["qty"] = pd.to_numeric(m["qty"], errors="coerce")

# 4e: Fill missing prices with median price
m["price"] = m["price"].fillna(m["price"].median())

# 4f: Drop rows that still have missing values
m = m.dropna()

print("\n4f: Clean Data:")
print(m)

# 4g: Save clean data without index
m.to_csv("sales_clean.csv", index=False)

print("\n4g: Saved as sales_clean.csv")
print("Shape:", m.shape)
