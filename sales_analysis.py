import pandas as pd

# Load the dataset
df = pd.read_csv("sales_data_v2.csv")

# Convert Order_Date into datetime format
df["Order_Date"] = pd.to_datetime(df["Order_Date"])

print("Sales Analysis Started!")
print("Total Records:", len(df))

# Calculate total sales
total_sales = df["Sales"].sum()

# Calculate total profit
total_profit = df["Profit"].sum()

# Calculate profit margin
profit_margin = (total_profit / total_sales) * 100

# Display business summary
print("\nBusiness Summary:")
print("Total Sales:", total_sales)
print("Total Profit:", round(total_profit, 2))
print("Profit Margin:", round(profit_margin, 2), "%")

# Product-wise sales analysis
product_sales = df.groupby("Product_Name")["Sales"].sum()

# Sort products from highest to lowest sales
product_sales = product_sales.sort_values(ascending=False)

# Display product sales
print("\nProduct-wise Sales:")
print(product_sales)

# Category-wise sales analysis
category_sales = df.groupby("Category")["Sales"].sum()

# Sort categories from highest to lowest
category_sales = category_sales.sort_values(ascending=False)

# Display category sales
print("\nCategory-wise Sales:")
print(category_sales)

# Region-wise sales analysis
region_sales = df.groupby("Region")["Sales"].sum()

# Sort regions from highest to lowest
region_sales = region_sales.sort_values(ascending=False)

print("\nRegion-wise Sales:")
print(region_sales)

# Payment mode analysis
payment_sales = df.groupby("Payment_Mode")["Sales"].sum()

# Sort payment modes from highest to lowest
payment_sales = payment_sales.sort_values(ascending=False)

print("\nPayment Mode Sales:")
print(payment_sales)

# Customer analysis
total_customers = df["Customer_ID"].nunique()

print("\nCustomer Analysis:")
print("Total Unique Customers:", total_customers)

# Customer-wise sales analysis
customer_sales = df.groupby("Customer_ID")["Sales"].sum()

# Sort customers by highest sales
customer_sales = customer_sales.sort_values(ascending=False)

# Display top 10 customers
print("\nTop 10 Customers by Sales:")
print(customer_sales.head(10))

# Monthly sales analysis
df["Month"] = df["Order_Date"].dt.month_name()

monthly_sales = df.groupby("Month")["Sales"].sum()

# Arrange months in calendar order
month_order = [
    "January", "February", "March", "April",
    "May", "June", "July", "August",
    "September", "October", "November", "December"
]

monthly_sales = monthly_sales.reindex(month_order)

print("\nMonthly Sales:")
print(monthly_sales)

# Quarterly sales analysis
df["Quarter"] = df["Order_Date"].dt.to_period("Q")

quarterly_sales = df.groupby("Quarter")["Sales"].sum()

print("\nQuarterly Sales:")
print(quarterly_sales)

# Yearly sales analysis
df["Year"] = df["Order_Date"].dt.year

yearly_sales = df.groupby("Year")["Sales"].sum()
yearly_profit = df.groupby("Year")["Profit"].sum()

print("\nYearly Sales:")
print(yearly_sales)

print("\nYearly Profit:")
print(yearly_profit)


# Customer purchase analysis
customer_orders = df.groupby("Customer_ID")["Order_ID"].count()

print("\nCustomer Purchase Count:")
print(customer_orders.head(10))

# Top 10 customers by number of orders
top_customers = customer_orders.sort_values(ascending=False).head(10)

print("\nTop 10 Customers by Order Count:")
print(top_customers)


# Calculate Average Order Value
average_order_value = df["Sales"].sum() / df["Order_ID"].nunique()

print("\nAverage Order Value:")
print(round(average_order_value, 2))


# Customer-wise revenue analysis
customer_revenue = df.groupby("Customer_ID")["Sales"].sum()

# Find top 10 customers by revenue
top_revenue_customers = customer_revenue.sort_values(
    ascending=False
).head(10)

print("\nTop 10 Customers by Revenue:")
print(top_revenue_customers)


# Customer segmentation
def classify_customer(revenue):
    if revenue > 700000:
        return "High Value"
    elif revenue >= 300000:
        return "Medium Value"
    else:
        return "Low Value"

customer_segments = customer_revenue.apply(classify_customer)

print("\nCustomer Segments:")
print(customer_segments.value_counts())



import matplotlib.pyplot as plt

# Customer segment chart
segment_counts = customer_segments.value_counts()

segment_counts.plot(kind="bar")

plt.title("Customer Segmentation")
plt.xlabel("Customer Segment")
plt.ylabel("Number of Customers")

plt.tight_layout()

plt.savefig(
    "reports/customer_segmentation_chart.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

# Revenue contribution by customer segment
customer_segment_data = customer_revenue.groupby(customer_segments).sum()

print("\nRevenue by Customer Segment:")
print(customer_segment_data)


# Revenue contribution percentage
segment_percentage = (
    customer_segment_data / customer_segment_data.sum()
) * 100

print("\nRevenue Contribution Percentage:")
print(segment_percentage.round(2))



# Revenue contribution pie chart
segment_percentage.plot(
    kind="pie",
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Revenue Contribution by Customer Segment")
plt.ylabel("")

plt.tight_layout()

plt.savefig(
    "reports/revenue_contribution_chart.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()


# Product-wise profit analysis
product_profit = df.groupby("Product_Name")["Profit"].sum()

top_products_profit = product_profit.sort_values(
    ascending=False
)

print("\nProduct Profit Analysis:")
print(top_products_profit)

# Product profitability chart
top_products_profit.plot(kind="barh")

plt.title("Profit by Product")
plt.xlabel("Total Profit")
plt.ylabel("Product Name")

plt.tight_layout()

plt.savefig(
    "reports/product_profit_chart.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()


# Calculate profit margin by product
product_sales = df.groupby("Product_Name")["Sales"].sum()

product_profit_margin = (
    product_profit / product_sales
) * 100

product_profit_margin = product_profit_margin.sort_values(
    ascending=False
)

print("\nProfit Margin by Product:")
print(product_profit_margin.round(2))


# Product profit margin chart
product_profit_margin.plot(kind="bar")

plt.title("Profit Margin by Product")
plt.xlabel("Product Name")
plt.ylabel("Profit Margin (%)")
plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig(
    "reports/product_profit_margin_chart.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()


# Category-wise profit analysis
category_profit = df.groupby("Category")["Profit"].sum()

category_profit = category_profit.sort_values(
    ascending=False
)

print("\nCategory-wise Profit:")
print(category_profit.round(2))


# Category-wise profit chart
category_profit.plot(kind="bar")

plt.title("Profit by Category")
plt.xlabel("Category")
plt.ylabel("Total Profit")
plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig(
    "reports/category_profit_chart.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

# Category-wise profit margin
category_sales = df.groupby("Category")["Sales"].sum()

category_profit_margin = (
    category_profit / category_sales
) * 100

category_profit_margin = category_profit_margin.sort_values(
    ascending=False
)

print("\nCategory-wise Profit Margin:")
print(category_profit_margin.round(2))

# Region-wise profit analysis
region_profit = df.groupby("Region")["Profit"].sum()

region_profit = region_profit.sort_values(
    ascending=False
)

print("\nRegion-wise Profit:")
print(region_profit.round(2))

# Region-wise profit chart
region_profit.plot(kind="bar")

plt.title("Profit by Region")
plt.xlabel("Region")
plt.ylabel("Total Profit")
plt.xticks(rotation=0)

plt.tight_layout()

plt.savefig(
    "reports/region_profit_chart.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

# Region-wise profit margin
region_sales = df.groupby("Region")["Sales"].sum()

region_profit_margin = (
    region_profit / region_sales
) * 100

region_profit_margin = region_profit_margin.sort_values(
    ascending=False
)

print("\nRegion-wise Profit Margin:")
print(region_profit_margin.round(2))


# Payment mode sales analysis
payment_sales = df.groupby("Payment_Mode")["Sales"].sum()

payment_sales = payment_sales.sort_values(
    ascending=False
)

print("\nPayment Mode Sales:")
print(payment_sales)

# Payment mode profit analysis
payment_profit = df.groupby("Payment_Mode")["Profit"].sum()

payment_profit = payment_profit.sort_values(
    ascending=False
)

print("\nPayment Mode Profit:")
print(payment_profit.round(2))

# Payment mode sales chart
payment_sales.plot(kind="bar")

plt.title("Sales by Payment Mode")
plt.xlabel("Payment Mode")
plt.ylabel("Total Sales")
plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig(
    "reports/payment_mode_sales_chart.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

# Payment mode profit margin
payment_profit_margin = (
    payment_profit / payment_sales
) * 100

payment_profit_margin = payment_profit_margin.sort_values(
    ascending=False
)

print("\nPayment Mode Profit Margin:")
print(payment_profit_margin.round(2))

# Payment mode profit margin chart
payment_profit_margin.plot(kind="bar")

plt.title("Profit Margin by Payment Mode")
plt.xlabel("Payment Mode")
plt.ylabel("Profit Margin (%)")
plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig(
    "reports/payment_profit_margin_chart.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()


# Quantity sold by product
product_quantity = df.groupby("Product_Name")["Quantity"].sum()

product_quantity = product_quantity.sort_values(
    ascending=False
)

print("\nQuantity Sold by Product:")
print(product_quantity)

# Quantity sold chart
product_quantity.plot(kind="bar")

plt.title("Quantity Sold by Product")
plt.xlabel("Product Name")
plt.ylabel("Total Units Sold")
plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig(
    "reports/product_quantity_chart.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

# Average selling price by product
average_price = df.groupby("Product_Name")["Unit_Price"].mean()

average_price = average_price.sort_values(
    ascending=False
)

print("\nAverage Selling Price by Product:")
print(average_price.round(2))

# Quantity sold by category
category_quantity = df.groupby("Category")["Quantity"].sum()

category_quantity = category_quantity.sort_values(
    ascending=False
)

print("\nQuantity Sold by Category:")
print(category_quantity)

# Quantity sold by category chart
category_quantity.plot(kind="bar")

plt.title("Quantity Sold by Category")
plt.xlabel("Category")
plt.ylabel("Total Units Sold")
plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig(
    "reports/category_quantity_chart.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

# Quantity sold by region
region_quantity = df.groupby("Region")["Quantity"].sum()

region_quantity = region_quantity.sort_values(
    ascending=False
)

print("\nQuantity Sold by Region:")
print(region_quantity)

# Quantity sold by region chart
region_quantity.plot(kind="bar")

plt.title("Quantity Sold by Region")
plt.xlabel("Region")
plt.ylabel("Total Units Sold")
plt.xticks(rotation=0)

plt.tight_layout()

plt.savefig(
    "reports/region_quantity_chart.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()


# Average Order Value by Region
region_aov = df.groupby("Region")["Sales"].mean()

region_aov = region_aov.sort_values(
    ascending=False
)

print("\nAverage Order Value by Region:")
print(region_aov.round(2))

# Average Order Value by Region chart
region_aov.plot(kind="bar")

plt.title("Average Order Value by Region")
plt.xlabel("Region")
plt.ylabel("Average Order Value")
plt.xticks(rotation=0)

plt.tight_layout()

plt.savefig(
    "reports/region_aov_chart.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

# Daily sales analysis
daily_sales = df.groupby("Order_Date")["Sales"].sum()

print("\nDaily Sales:")
print(daily_sales.head(10))

# Daily sales trend chart
daily_sales.plot(kind="line", figsize=(12, 5))

plt.title("Daily Sales Trend - 2025")
plt.xlabel("Order Date")
plt.ylabel("Total Sales")

plt.tight_layout()

plt.savefig(
    "reports/daily_sales_trend_chart.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

# Weekday vs Weekend Sales Analysis

df["Day_Type"] = df["Order_Date"].dt.dayofweek

df["Day_Type"] = df["Day_Type"].apply(
    lambda day: "Weekend" if day >= 5 else "Weekday"
)

day_type_sales = df.groupby("Day_Type")["Sales"].sum()

print("\nWeekday vs Weekend Sales:")
print(day_type_sales)

# Weekday vs Weekend Sales Chart
day_type_sales.plot(kind="bar")

plt.title("Weekday vs Weekend Sales")
plt.xlabel("Day Type")
plt.ylabel("Total Sales")
plt.xticks(rotation=0)

plt.tight_layout()

plt.savefig(
    "reports/weekday_weekend_sales_chart.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()


# Best and Worst Sales Days

best_sales_day = daily_sales.idxmax()
worst_sales_day = daily_sales.idxmin()

highest_daily_sales = daily_sales.max()
lowest_daily_sales = daily_sales.min()

print("\nBest Sales Day:")
print("Date:", best_sales_day)
print("Sales:", highest_daily_sales)

print("\nWorst Sales Day:")
print("Date:", worst_sales_day)
print("Sales:", lowest_daily_sales)

# Correlation Analysis

correlation = df[["Quantity", "Sales", "Profit"]].corr()

print("\nCorrelation Analysis:")
print(correlation.round(2))


# Outlier Detection using IQR

Q1 = df["Sales"].quantile(0.25)
Q3 = df["Sales"].quantile(0.75)

IQR = Q3 - Q1

lower_limit = Q1 - 1.5 * IQR
upper_limit = Q3 + 1.5 * IQR

outliers = df[
    (df["Sales"] < lower_limit) |
    (df["Sales"] > upper_limit)
]

print("\nOutlier Analysis:")
print("Lower Limit:", lower_limit)
print("Upper Limit:", upper_limit)
print("Number of Outliers:", len(outliers))

# Top 10 Outlier Transactions

top_outliers = outliers.sort_values(
    by="Sales",
    ascending=False
).head(10)

print("\nTop 10 Outlier Transactions:")
print(
    top_outliers[
        ["Order_ID", "Product_Name", "Region", "Sales", "Profit"]
    ]
)

# High-Value Transaction Analysis

high_value_transactions = df[
    df["Sales"] > 100000
]

print("\nHigh-Value Transaction Analysis:")
print("Number of High-Value Transactions:",
      len(high_value_transactions))

print("Total Sales from High-Value Transactions:",
      high_value_transactions["Sales"].sum())

print("Total Profit from High-Value Transactions:",
      round(high_value_transactions["Profit"].sum(), 2))



# Final Business Summary

print("\n========== SALES BUSINESS SUMMARY ==========")

print("Total Orders:", df["Order_ID"].nunique())
print("Total Customers:", df["Customer_ID"].nunique())

print("Total Sales:", df["Sales"].sum())

print("Total Profit:", round(df["Profit"].sum(), 2))

print("Overall Profit Margin:",
      round((df["Profit"].sum() / df["Sales"].sum()) * 100, 2), "%")

print("Best Selling Product:",
      df.groupby("Product_Name")["Sales"].sum().idxmax())

print("Best Performing Region:",
      df.groupby("Region")["Sales"].sum().idxmax())

print("Best Payment Mode:",
      df.groupby("Payment_Mode")["Sales"].sum().idxmax())

print("============================================")


# Export Product Sales Report

product_sales.to_csv(
    "reports/product_sales_report.csv"
)

print("\nProduct Sales Report Exported Successfully!")

# Export Category Sales Report

category_sales.to_csv(
    "reports/category_sales_report.csv"
)

print("\nCategory Sales Report Exported Successfully!")

# Export Region Sales Report

region_sales.to_csv(
    "reports/region_sales_report.csv"
)

print("\nRegion Sales Report Exported Successfully!")

# Export Payment Mode Sales Report

payment_sales.to_csv(
    "reports/payment_sales_report.csv"
)

print("\nPayment Sales Report Exported Successfully!")

# Export Monthly Sales Report

monthly_sales.to_csv(
    "reports/monthly_sales_report.csv"
)

print("\nMonthly Sales Report Exported Successfully!")

# Export Quarterly Sales Report

quarterly_sales.to_csv(
    "reports/quarterly_sales_report.csv"
)

print("\nQuarterly Sales Report Exported Successfully!")

# Export Product Profit Report

product_profit.to_csv(
    "reports/product_profit_report.csv"
)

print("\nProduct Profit Report Exported Successfully!")

# Export Customer Segmentation Report

segment_counts.to_csv(
    "reports/customer_segmentation_report.csv"
)

print("\nCustomer Segmentation Report Exported Successfully!")

# Export High-Value Transactions Report

high_value_transactions.to_csv(
    "reports/high_value_transactions_report.csv",
    index=False
)

print("\nHigh-Value Transactions Report Exported Successfully!")

# Export Outlier Transactions Report

outliers.to_csv(
    "reports/outlier_transactions_report.csv",
    index=False
)

print("\nOutlier Transactions Report Exported Successfully!")

# Export Daily Sales Report

daily_sales.to_csv(
    "reports/daily_sales_report.csv"
)

print("\nDaily Sales Report Exported Successfully!")

# Export Average Order Value Report

region_aov.to_csv(
    "reports/region_aov_report.csv"
)

print("\nRegion AOV Report Exported Successfully!")

# Export Product Profit Margin Report

product_profit_margin.to_csv(
    "reports/product_profit_margin_report.csv"
)

print("\nProduct Profit Margin Report Exported Successfully!")

# Export Category Profit Margin Report

category_profit_margin.to_csv(
    "reports/category_profit_margin_report.csv"
)

print("\nCategory Profit Margin Report Exported Successfully!")

# Export Region Profit Margin Report

region_profit_margin.to_csv(
    "reports/region_profit_margin_report.csv"
)

print("\nRegion Profit Margin Report Exported Successfully!")

# Export Payment Mode Profit Margin Report

payment_profit_margin.to_csv(
    "reports/payment_profit_margin_report.csv"
)

print("\nPayment Profit Margin Report Exported Successfully!")



