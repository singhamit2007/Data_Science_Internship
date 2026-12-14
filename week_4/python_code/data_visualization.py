import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Load cleaned dataset
df = pd.read_csv("output/cleaned_business_data.csv")

# Create output folder
os.makedirs("output", exist_ok=True)

# Set visualization style
sns.set_theme(style="whitegrid")


# 1. SALES BY COUNTRY
plt.figure(figsize=(10, 6))

country_sales = df.groupby("Country")["Sales"].sum().sort_values(ascending=False)

sns.barplot(x=country_sales.index, y=country_sales.values)

plt.title("Total Sales by Country")
plt.xlabel("Country")
plt.ylabel("Total Sales")
plt.xticks(rotation=45)

plt.tight_layout()
plt.savefig("output/sales_by_country.png")
plt.show()
plt.close()


# 2. SALES BY PRODUCT
plt.figure(figsize=(10, 6))

product_sales = df.groupby("Product")["Sales"].sum().sort_values(ascending=False)

sns.barplot(x=product_sales.index, y=product_sales.values)

plt.title("Total Sales by Product")
plt.xlabel("Product")
plt.ylabel("Total Sales")
plt.xticks(rotation=45)

plt.tight_layout()
plt.savefig("output/sales_by_product.png")
plt.show()
plt.close()


# 3. PROFIT BY SEGMENT
plt.figure(figsize=(10, 6))

segment_profit = df.groupby("Segment")["Profit"].sum().sort_values(ascending=False)

sns.barplot(x=segment_profit.index, y=segment_profit.values)

plt.title("Total Profit by Segment")
plt.xlabel("Segment")
plt.ylabel("Total Profit")

plt.tight_layout()
plt.savefig("output/profit_by_segment.png")
plt.show()
plt.close()


# 4. MONTHLY SALES TREND
df["Date"] = pd.to_datetime(df["Date"])

monthly_sales = (
    df.groupby(df["Date"].dt.to_period("M"))["Sales"]
    .sum()
)

monthly_sales.index = monthly_sales.index.astype(str)

plt.figure(figsize=(12, 6))

sns.lineplot(x=monthly_sales.index, y=monthly_sales.values, marker="o")

plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Total Sales")
plt.xticks(rotation=45)

plt.tight_layout()
plt.savefig("output/monthly_sales_trend.png")
plt.show()
plt.close()


print("\nAll visualizations created successfully!")
print("Charts saved in the output folder.")