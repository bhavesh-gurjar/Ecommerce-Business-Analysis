CREATE DATABASE IF NOT EXISTS ecommerce_analysis;

USE ecommerce_analysis;

-- 1. Total Sales
SELECT SUM(Sales) AS Total_Sales
FROM superstore;

-- 2. Total Profit
SELECT SUM(Profit) AS Total_Profit
FROM superstore;

-- 3. Total Quantity
SELECT SUM(Quantity) AS Total_Quantity
FROM superstore;

-- 4. Average Discount
SELECT AVG(Discount) AS Average_Discount
FROM superstore;

-- 5. Profit by Category
SELECT Category, SUM(Profit) AS Total_Profit
FROM superstore
GROUP BY Category
ORDER BY Total_Profit DESC;

-- 6. Sales by Category
SELECT Category, SUM(Sales) AS Total_Sales
FROM superstore
GROUP BY Category
ORDER BY Total_Sales DESC;

-- 7. Sales by Region
SELECT Region, SUM(Sales) AS Total_Sales
FROM superstore
GROUP BY Region;

-- 8. Profit by Region
SELECT Region, SUM(Profit) AS Total_Profit
FROM superstore
GROUP BY Region;

-- 9. Top 10 Products
SELECT `Product Name`, SUM(Sales) AS Total_Sales
FROM superstore
GROUP BY `Product Name`
ORDER BY Total_Sales DESC
LIMIT 10;

-- 10. Top 10 Customers
SELECT `Customer Name`, SUM(Sales) AS Total_Sales
FROM superstore
GROUP BY `Customer Name`
ORDER BY Total_Sales DESC
LIMIT 10;

-- 11. Monthly Sales
SELECT DATE_FORMAT(`Order Date`, '%Y-%m') AS Month,
       SUM(Sales) AS Monthly_Sales
FROM superstore
GROUP BY Month
ORDER BY Month;

-- 12. Total Unique Orders
SELECT COUNT(DISTINCT `Order ID`) AS Total_Orders
FROM superstore;









