# Name: Ujjwal Kumar
# Roll Number: RU-25-11554
# Unit: 5 | Question: 5.1

import pandas as pd
import numpy as np

data = [
    [101, "2026-01-01", "North", "Electronics", "Mouse", 3, 500],
    [102, "2026-01-02", "South", "Stationery", "Notebook", 5, 80],
    [103, "2026-01-03", "East", "Electronics", "Keyboard", 2, 900],
    [104, "2026-01-04", "West", "Furniture", "Chair", 1, 2500],
    [105, "2026-01-05", "North", "Stationery", "Pen", 10, 20],
    [106, "2026-01-06", "South", "Electronics", "Mouse", 4, 500],
    [107, "2026-01-07", "East", "Furniture", "Desk", 1, 4000],
    [108, "2026-01-08", "West", "Stationery", "Notebook", 6, 80],
    [109, "2026-01-09", "North", "Electronics", "Keyboard", 2, 900],
    [110, "2026-01-10", "South", "Furniture", "Chair", 2, 2500],
    [111, "2026-01-11", "East", "Stationery", "Pen", 8, 20],
    [112, "2026-01-12", "West", "Electronics", "Mouse", 5, 500],
    [113, "2026-01-13", "North", "Furniture", "Desk", 1, 4000],
    [114, "2026-01-14", "South", "Stationery", "Notebook", 4, 80],
    [115, "2026-01-15", "East", "Electronics", "Keyboard", 3, 900]
]
columns = ["Order_ID", "Date", "Region", "Category", "Product", "Units_Sold", "Unit_Price"]
df = pd.DataFrame(data, columns=columns)
df.loc[2, "Units_Sold"] = np.nan
df.loc[7, "Region"] = np.nan
df = pd.concat([df, df.iloc[[0, 1]]], ignore_index=True)

df = df.drop_duplicates()
df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
df["Region"] = df["Region"].fillna(df["Region"].mode()[0])
df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]

print("Cleaned data:\n", df)
print("\nSelected rows using loc:\n", df.loc[df["Total_Sales"] > 1000])
print("\nFirst five rows using iloc:\n", df.iloc[:5])
print("\nRegion summary:\n", df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]))
print("\nCategory summary:\n", df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]))
print("\nDescription:\n", df.describe())
df.to_csv("cleaned_sales.csv", index=False)
