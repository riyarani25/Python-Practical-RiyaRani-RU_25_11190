# Name: Riya Rani
# Roll No: RU-25-11190
# Unit: 5
# Question: 5.1

import pandas as pd
import numpy as np

data = {
    "Order_ID": list(range(1, 16)),
    "Date": ["2026-01-01"] * 15,
    "Region": ["North", "South", "East", "West", "North",
               "South", "East", "West", "North", "South",
               "East", "West", "North", "South", "East"],
    "Category": ["A", "B", "A", "B", "A", "B", "A", "B",
                 "A", "B", "A", "B", "A", "B", "A"],
    "Product": ["Pen", "Book", "Bag", "Pen", "Book",
                "Bag", "Pen", "Book", "Bag", "Pen",
                "Book", "Bag", "Pen", "Book", "Bag"],
    "Units_Sold": [10, 20, np.nan, 15, 12, 18, 14,
                   10, 20, 25, 12, 16, 10, 20, 15],
    "Unit_Price": [20, 50, 100, 20, np.nan, 100, 20,
                   50, 100, 20, 50, 100, 20, 50, 100]
}

df = pd.DataFrame(data)

# Add two duplicate rows
df = pd.concat([df, df.iloc[[0, 1]]], ignore_index=True)

print("Original Data:")
print(df)

# Remove duplicates
df.drop_duplicates(inplace=True)

# Fill missing values
df["Units_Sold"] = df["Units_Sold"].fillna(
    df["Units_Sold"].median())

df["Unit_Price"] = df["Unit_Price"].fillna(
    df["Unit_Price"].median())

# Calculate sales
df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]

print("\nCleaned Data:")
print(df)

print("\nUsing loc:")
print(df.loc[df["Units_Sold"] > 15])

print("\nUsing iloc:")
print(df.iloc[:5])

print("\nRegion Summary:")
print(df.groupby("Region")["Total_Sales"].agg(
    ["sum", "mean", "count"]))

print("\nCategory Summary:")
print(df.groupby("Category")["Total_Sales"].agg(
    ["sum", "mean", "count"]))

print("\nStatistics:")
print(df.describe())
