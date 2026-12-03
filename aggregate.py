# ==========================================
# Lab 15 Reflection
# ==========================================

# 1. The charts show revenue by region, monthly revenue trends,
# and order revenue distribution. Clear titles and labels help
# someone understand the main findings quickly.

# 2. The South region generated the most revenue at $605,454.95.
# November had $191,042.55 in revenue. The histogram helps show
# how order revenue is distributed across the dataset.

# 3. The most difficult part was grouping the data and creating
# charts. The lab helped me understand how Python can summarize
# sales data and display business findings visually.



import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load cleaned sales data
df = pd.read_csv("data/clean_sales.csv")

# Convert order_date to datetime
df["order_date"] = pd.to_datetime(df["order_date"])

print(df.head())
#=================================================================
# Exercise 1: Total revenue by region

# Exercise 1: Total Revenue by Region

revenue_by_region = df.groupby("region")["revenue"].sum()

print("\nTotal Revenue by Region:")
print(revenue_by_region)

# Create bar chart
plt.figure(figsize=(8, 5))
revenue_by_region.plot(kind="bar")

plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Total Revenue ($)")

plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png")
plt.show()
#=================================================================
# Exercise 2: Total revenue by month

df["month"] = df["order_date"].dt.to_period("M")

monthly_revenue = df.groupby("month")["revenue"].sum()

print("\nTotal Revenue by Month:")
print(monthly_revenue)
#=================================================================
# Exercise 3: Monthly revenue line chart

monthly_revenue.plot(kind="line", marker="o", figsize=(10, 5))

plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue ($)")
plt.xticks(rotation=45)
plt.grid(True)

plt.tight_layout()
plt.savefig("charts/monthly_revenue.png")
plt.show()
#=================================================================
# Exercise 4: Order size distribution

plt.figure(figsize=(10, 5))

plt.hist(df["revenue"], bins=20, edgecolor="black")

plt.title("Distribution of Order Revenue")
plt.xlabel("Order Revenue ($)")
plt.ylabel("Number of Orders")

plt.tight_layout()
plt.savefig("charts/order_distribution.png")
plt.show()
#=================================================================
# Exercise 5: Seaborn order revenue distribution

plt.figure(figsize=(10, 5))

sns.histplot(data=df, x="revenue", bins=20)

plt.title("Order Revenue Distribution Using Seaborn")
plt.xlabel("Order Revenue ($)")
plt.ylabel("Number of Orders")

plt.tight_layout()
plt.savefig("charts/seaborn_order_distribution.png")
plt.show()
# Exercise 6: Total revenue and order count by region

region_summary = df.groupby("region").agg(
    total_revenue=("revenue", "sum"),
    order_count=("order_id", "count")
)

print("\nRevenue and Order Count by Region:")
print(region_summary)
#=================================================================
# Exercise 7: Revenue by Product Category
# A bar chart is appropriate for comparing revenue across categories.

revenue_by_category = df.groupby("product_category")["revenue"].sum().reset_index()

plt.figure(figsize=(10, 5))
plt.bar(revenue_by_category["product_category"], revenue_by_category["revenue"])

plt.title("Revenue by Product Category")
plt.xlabel("Product Category")
plt.ylabel("Total Revenue ($)")
plt.xticks(rotation=45)

plt.tight_layout()
plt.savefig("charts/q4_custom.png")
plt.show()

# Additional Analysis: Mean and Median Order Revenue

mean_revenue = df["revenue"].mean()
median_revenue = df["revenue"].median()

print("\nMean Order Revenue:")
print(round(mean_revenue, 2))

print("\nMedian Order Revenue:")
print(round(median_revenue, 2))