
import pandas as pd
import random
from datetime import datetime, timedelta

# Make results reproducible
random.seed(42)

# Product information
products = [
    {"Product_ID": 101, "Product_Name": "Laptop", "Category": "Electronics", "Unit_Price": 55000},
    {"Product_ID": 102, "Product_Name": "Mobile Phone", "Category": "Electronics", "Unit_Price": 25000},
    {"Product_ID": 103, "Product_Name": "Headphones", "Category": "Electronics", "Unit_Price": 2000},
    {"Product_ID": 104, "Product_Name": "Office Chair", "Category": "Furniture", "Unit_Price": 7000},
    {"Product_ID": 105, "Product_Name": "Desk", "Category": "Furniture", "Unit_Price": 12000},
    {"Product_ID": 106, "Product_Name": "Notebook", "Category": "Stationery", "Unit_Price": 100},
    {"Product_ID": 107, "Product_Name": "Pen Set", "Category": "Stationery", "Unit_Price": 250},
    {"Product_ID": 108, "Product_Name": "Running Shoes", "Category": "Fashion", "Unit_Price": 3000},
    {"Product_ID": 109, "Product_Name": "Backpack", "Category": "Fashion", "Unit_Price": 1500},
    {"Product_ID": 110, "Product_Name": "Water Bottle", "Category": "Accessories", "Unit_Price": 500}
]

regions = ["North", "South", "East", "West", "Central"]
payment_modes = ["UPI", "Credit Card", "Debit Card", "Cash", "Net Banking"]

# Generate 10,000 sales records
sales_data = []

start_date = datetime(2025, 1, 1)

for i in range(10000):
    product = random.choice(products)
    quantity = random.randint(1, 5)
    unit_price = product["Unit_Price"]

    sales = quantity * unit_price
    profit = round(sales * random.uniform(0.08, 0.30), 2)

    order_date = start_date + timedelta(days=random.randint(0, 364))

    sales_data.append({
        "Order_ID": f"ORD{10001 + i}",
        "Order_Date": order_date.strftime("%Y-%m-%d"),
        "Product_ID": product["Product_ID"],
        "Product_Name": product["Product_Name"],
        "Category": product["Category"],
        "Region": random.choice(regions),
        "Customer_ID": f"CUST{random.randint(1001, 2000)}",
        "Quantity": quantity,
        "Unit_Price": unit_price,
        "Sales": sales,
        "Profit": profit,
        "Payment_Mode": random.choice(payment_modes)
    })

# Convert data into a Pandas DataFrame
df = pd.DataFrame(sales_data)

# Save dataset as CSV
df.to_csv("sales_data_v2.csv", index=False)

print("Dataset created successfully!")
print("Total records:", len(df))
print("Total columns:", len(df.columns))
print("Column names:", df.columns.tolist())
print("Missing values:", df.isnull().sum().sum())

print(df.head())

# Load the saved CSV file
df = pd.read_csv("sales_data_v2.csv")

# Convert Order_Date to datetime
df["Order_Date"] = pd.to_datetime(df["Order_Date"])

# Check the updated data type
print("Updated Order_Date type:")
print(df["Order_Date"].dtype)

# Display dataset information
print("\nDataset loaded successfully!")
print("Total rows:", df.shape[0])
print("Total columns:", df.shape[1])

# Display first 5 records
print(df.head())

# Check data types
print("\nColumn Data Types:")
print(df.dtypes)

# Check for missing values
print("\nMissing Values in Each Column:")
print(df.isnull().sum())


# Check whether Sales calculations are correct
df["Expected_Sales"] = df["Quantity"] * df["Unit_Price"]

df["Sales_Check"] = df["Sales"] == df["Expected_Sales"]

print("\nSales Calculation Check:")
print(df["Sales_Check"].value_counts())

# Check Profit percentage
df["Profit_Percentage"] = (df["Profit"] / df["Sales"]) * 100

df["Profit_Check"] = (
    (df["Profit_Percentage"] >= 8) &
    (df["Profit_Percentage"] <= 30)
)

print("\nProfit Calculation Check:")
print(df["Profit_Check"].value_counts())

# Check duplicate Order IDs
duplicate_orders = df["Order_ID"].duplicated().sum()

print("\nDuplicate Order IDs:")
print(duplicate_orders)

# Generate descriptive statistics
print("\nStatistical Summary:")
print(df[["Sales", "Profit", "Quantity", "Unit_Price"]].describe())

# Calculate total sales and total profit
total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()

print("\nBusiness Summary:")
print("Total Sales:", total_sales)
print("Total Profit:", round(total_profit, 2))

# Calculate overall profit margin
profit_margin = (total_profit / total_sales) * 100

print("Overall Profit Margin:", round(profit_margin, 2), "%")

# Product-wise sales analysis
product_sales = df.groupby("Product_Name")["Sales"].sum()

# Sort products from highest to lowest sales
product_sales = product_sales.sort_values(ascending=False)

print("\nProduct-wise Sales:")
print(product_sales)

# Category-wise sales analysis
category_sales = df.groupby("Category")["Sales"].sum()

# Sort categories from highest to lowest
category_sales = category_sales.sort_values(ascending=False)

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

# Sort from highest to lowest
payment_sales = payment_sales.sort_values(ascending=False)

print("\nPayment Mode Sales:")
print(payment_sales)

# Customer analysis
total_customers = df["Customer_ID"].nunique()

print("\nCustomer Analysis:")
print("Total Unique Customers:", total_customers)

# Customer-wise sales analysis
customer_sales = df.groupby("Customer_ID")["Sales"].sum()

# Sort customers by sales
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