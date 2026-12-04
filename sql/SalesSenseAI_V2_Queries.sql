-- ==========================================
-- SalesSense AI Version 2.0
-- SQL Business Analysis Project
-- Database: SalesSenseAI_V2
-- Total Records: 10,000
-- ==========================================

USE SalesSenseAI_V2;

-- Lesson 1: View All Sales Records
SELECT *
FROM Sales;

-- Lesson 2: Count Total Records
SELECT COUNT(*) AS Total_Records
FROM Sales;

-- Lesson 3: View First 10 Records
SELECT TOP 10 *
FROM Sales;

-- Lesson 4: Calculate Total Sales
SELECT SUM(Sales) AS Total_Sales
FROM Sales;

-- Lesson 5: Calculate Total Profit
SELECT SUM(Profit) AS Total_Profit
FROM Sales;

-- ==========================================
-- Lesson 6: Profit Margin by Product
-- ==========================================

SELECT
    Product_Name,
    ROUND(SUM(Profit) * 100.0 / SUM(Sales), 2) AS Profit_Margin
FROM Sales
GROUP BY Product_Name
ORDER BY Profit_Margin DESC;


-- ==========================================
-- Lesson 7: Profit Margin by Category
-- ==========================================

SELECT
    Category,
    ROUND(SUM(Profit) * 100.0 / SUM(Sales), 2) AS Profit_Margin
FROM Sales
GROUP BY Category
ORDER BY Profit_Margin DESC;


-- ==========================================
-- Lesson 8: Profit Margin by Region
-- ==========================================

SELECT
    Region,
    ROUND(SUM(Profit) * 100.0 / SUM(Sales), 2) AS Profit_Margin
FROM Sales
GROUP BY Region
ORDER BY Profit_Margin DESC;


-- ==========================================
-- Lesson 9: Profit Margin by Payment Mode
-- ==========================================

SELECT
    Payment_Mode,
    ROUND(SUM(Profit) * 100.0 / SUM(Sales), 2) AS Profit_Margin
FROM Sales
GROUP BY Payment_Mode
ORDER BY Profit_Margin DESC;


-- ==========================================
-- Lesson 10: Total Sales and Profit by Product
-- ==========================================

SELECT
    Product_Name,
    SUM(Sales) AS Total_Sales,
    ROUND(SUM(Profit), 2) AS Total_Profit
FROM Sales
GROUP BY Product_Name
ORDER BY Total_Sales DESC;

-- ==========================================
-- Lesson 11: Total Sales and Profit by Category
-- ==========================================

SELECT
    Category,
    SUM(Sales) AS Total_Sales,
    ROUND(SUM(Profit), 2) AS Total_Profit
FROM Sales
GROUP BY Category
ORDER BY Total_Sales DESC;


-- ==========================================
-- Lesson 12: Total Sales and Profit by Region
-- ==========================================

SELECT
    Region,
    SUM(Sales) AS Total_Sales,
    ROUND(SUM(Profit), 2) AS Total_Profit
FROM Sales
GROUP BY Region
ORDER BY Total_Sales DESC;


-- ==========================================
-- Lesson 13: Total Sales and Profit by Payment Mode
-- ==========================================

SELECT
    Payment_Mode,
    SUM(Sales) AS Total_Sales,
    ROUND(SUM(Profit), 2) AS Total_Profit
FROM Sales
GROUP BY Payment_Mode
ORDER BY Total_Sales DESC;


-- ==========================================
-- Lesson 14: Average Order Value
-- ==========================================

SELECT
    ROUND(AVG(CAST(Sales AS DECIMAL(18,2))), 2) AS Average_Order_Value
FROM Sales;


-- ==========================================
-- Lesson 15: Average Order Value by Region
-- ==========================================

SELECT
    Region,
    ROUND(AVG(CAST(Sales AS DECIMAL(18,2))), 2) AS Average_Order_Value
FROM Sales
GROUP BY Region
ORDER BY Average_Order_Value DESC;

-- ==========================================
-- Lesson 16: Count Orders by Product
-- ==========================================

SELECT
    Product_Name,
    COUNT(Order_ID) AS Total_Orders
FROM Sales
GROUP BY Product_Name
ORDER BY Total_Orders DESC;


-- ==========================================
-- Lesson 17: Count Orders by Category
-- ==========================================

SELECT
    Category,
    COUNT(Order_ID) AS Total_Orders
FROM Sales
GROUP BY Category
ORDER BY Total_Orders DESC;


-- ==========================================
-- Lesson 18: Count Orders by Region
-- ==========================================

SELECT
    Region,
    COUNT(Order_ID) AS Total_Orders
FROM Sales
GROUP BY Region
ORDER BY Total_Orders DESC;


-- ==========================================
-- Lesson 19: Count Orders by Payment Mode
-- ==========================================

SELECT
    Payment_Mode,
    COUNT(Order_ID) AS Total_Orders
FROM Sales
GROUP BY Payment_Mode
ORDER BY Total_Orders DESC;


-- ==========================================
-- Lesson 20: Highest and Lowest Sales Transactions
-- ==========================================

-- Highest Sales Transaction

SELECT TOP 1 *
FROM Sales
ORDER BY Sales DESC;

-- Lowest Sales Transaction

SELECT TOP 1 *
FROM Sales
ORDER BY Sales ASC;

-- ==========================================
-- Lesson 21: Monthly Sales Analysis
-- ==========================================

SELECT
    MONTH(Order_Date) AS Month_Number,
    DATENAME(MONTH, Order_Date) AS Month_Name,
    SUM(Sales) AS Total_Sales
FROM Sales
GROUP BY
    MONTH(Order_Date),
    DATENAME(MONTH, Order_Date)
ORDER BY Month_Number;


-- ==========================================
-- Lesson 22: Quarterly Sales Analysis
-- ==========================================

SELECT
    DATEPART(QUARTER, Order_Date) AS Quarter_Number,
    SUM(Sales) AS Total_Sales
FROM Sales
GROUP BY DATEPART(QUARTER, Order_Date)
ORDER BY Quarter_Number;


-- ==========================================
-- Lesson 23: Yearly Sales Analysis
-- ==========================================

SELECT
    YEAR(Order_Date) AS Sales_Year,
    SUM(Sales) AS Total_Sales,
    ROUND(SUM(Profit), 2) AS Total_Profit
FROM Sales
GROUP BY YEAR(Order_Date)
ORDER BY Sales_Year;


-- ==========================================
-- Lesson 24: Average Sales and Profit by Region
-- ==========================================

SELECT
    Region,
    COUNT(Order_ID) AS Total_Orders,
    ROUND(AVG(CAST(Sales AS DECIMAL(18,2))), 2) AS Average_Sales,
    ROUND(AVG(Profit), 2) AS Average_Profit
FROM Sales
GROUP BY Region
ORDER BY Average_Sales DESC;


-- ==========================================
-- Lesson 25: Final SQL Business Summary
-- ==========================================

SELECT
    COUNT(Order_ID) AS Total_Orders,
    COUNT(DISTINCT Customer_ID) AS Total_Customers,
    SUM(Sales) AS Total_Sales,
    ROUND(SUM(Profit), 2) AS Total_Profit,
    ROUND(
        SUM(Profit) * 100.0 / SUM(Sales),
        2
    ) AS Overall_Profit_Margin,
    MAX(Sales) AS Highest_Transaction,
    MIN(Sales) AS Lowest_Transaction,
    ROUND(AVG(CAST(Sales AS DECIMAL(18,2))), 2) AS Average_Order_Value
FROM Sales;