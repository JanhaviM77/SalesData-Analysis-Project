# SalesVision – Sales Data Analytics & Insights

A data analytics portfolio project analysing 10,000 sales records using Python, Pandas, NumPy, SQL Server and Power BI.

## Project Overview

SalesVision is a sales data analytics project focused on analysing business performance through data exploration, SQL queries, visualisation and interactive dashboards.

The project uses a dataset containing 10,000 sales transactions to explore sales trends, product performance, regional performance, customer segments and profitability.

It demonstrates the complete data analysis workflow, from data generation and validation to SQL analysis and interactive Power BI dashboard development.

## Technologies Used

- **Python:** Data analysis and data processing
- **Pandas & NumPy:** Data manipulation and analysis
- **Matplotlib:** Data visualisation
- **SQL Server:** Data querying and business analysis
- **Power BI:** Interactive dashboard development
- **DAX:** Measures and calculated columns
- **Power Query:** Data preparation
- **Microsoft Excel:** Data handling
- **Git & GitHub:** Version control and project hosting

## Dataset Information

- Total records: 10,000
- Total columns: 12
- Unique customers: 999
- Products: 10
- Regions: 5
- Payment methods: 5
- Data period: January–December 2025
- Missing values: 0
- Duplicate Order IDs: 0

## Python Analysis

Performed Python-based data analysis using Pandas, NumPy and Matplotlib.

Key activities include:

- Data generation and validation
- Data cleaning and exploration
- Product and category sales analysis
- Regional and payment method analysis
- Monthly and quarterly sales analysis
- Customer segmentation
- Profit and profit margin analysis
- Outlier detection
- Sales trend visualisation
- CSV report generation

## SQL Analysis

Completed 25 SQL business analysis lessons using SQL Server.

Topics covered:

- SELECT, WHERE and ORDER BY
- Aggregate functions
- GROUP BY
- Joins and subqueries
- Common Table Expressions (CTEs)
- Profit margin calculations
- Product, category and regional analysis
- Payment method analysis
- Average Order Value (AOV)
- Monthly, quarterly and yearly analysis
- Highest and lowest transactions
- Business performance summary

SQL queries are available in:

`sql/SalesSenseAI_V2_Queries.sql`

## Key Business Insights

| Metric | Result |
|---|---:|
| Total Orders | 10,000 |
| Unique Customers | 999 |
| Total Sales | ₹30.92 Crore |
| Total Profit | ₹5.82 Crore |
| Overall Profit Margin | 18.81% |
| Average Order Value | ₹30,920.82 |
| Highest Transaction | ₹2,75,000 |
| Lowest Transaction | ₹100 |
| Best-Selling Product | Laptop |
| Best-Performing Region | South |
| Highest Sales Month | October |
| Best-Performing Payment Mode | Net Banking |

## Power BI Dashboard

Developed a three-page interactive Power BI dashboard to analyse business performance and present key insights.

### Page 1: Executive Overview

- Overall sales, profit, orders and average order value KPIs
- Monthly sales trends
- Quarterly sales performance
- Regional sales performance
- Sales contribution by category
- Interactive Region and Order Date slicers

### Page 2: Product & Regional Analysis

- Total products and quantity sold
- Average selling price
- Best-selling product
- Top 5 products by sales
- Sales by product category
- Product profit analysis
- Product quantity analysis

### Page 3: Customer & Profitability Analysis

- Total customer analysis
- High, medium and low-value customer segmentation
- Customer segment breakdown
- Top 10 customers by sales
- Profit by payment mode
- Profit margin by category
- Sales by customer segment

## Dashboard Preview

### 1. Executive Overview

![Executive Overview](dashboard_screenshots/Executive_Overview.png)

### 2. Product & Regional Analysis

![Product & Regional Analysis](dashboard_screenshots/Product_Regional_Analysis.png)

### 3. Customer & Profitability Analysis

![Customer & Profitability Analysis](dashboard_screenshots/Customer_Profitability_Analysis.png)

## Project Structure

```text
SalesData-Analysis-Project/
│
├── generate_sales_data.py
├── sales_analysis.py
├── sales_data_v2.csv
├── SalesData_Analysis_Dashboard.pbix
├── README.md
│
├── dashboard_screenshots/
│   ├── Executive_Overview.png
│   ├── Product_Regional_Analysis.png
│   └── Customer_Profitability_Analysis.png
│
├── reports/
│   ├── CSV analysis reports
│   └── PNG visualisations
│
└── sql/
    └── SalesSenseAI_V2_Queries.sql
```

## Learning Outcomes

- Gained practical experience in Python-based data analysis.
- Developed SQL querying and business analysis skills.
- Practised data cleaning, validation and exploratory data analysis.
- Created interactive dashboards using Power BI.
- Used DAX measures and calculated columns.
- Analysed business performance and identified key insights.
- Gained experience in managing projects using Git and GitHub.

## Project Purpose

This project demonstrates practical data analytics skills by combining Python, SQL Server and Power BI to transform sales data into meaningful business insights.

It showcases the data analysis workflow from data preparation and exploration to business reporting and dashboard development.