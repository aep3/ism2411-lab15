
import pandas as pd
import matplotlib.pyplot as plt

# Load cleaned sales data
df = pd.read_csv("data/clean_sales.csv")

# Convert order_date to datetime
df["order_date"] = pd.to_datetime(df["order_date"])

print(df.head())

# Exercise 1: Total revenue by region

revenue_by_region = df.groupby("region")["revenue"].sum()

print("\nTotal Revenue by Region:")
print(revenue_by_region)

