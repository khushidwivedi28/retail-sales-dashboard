-- Total Sales
SELECT SUM(Sales)
FROM orders;

-- Total Profit
SELECT SUM(Profit)
FROM orders;

-- Top Cities
SELECT City, SUM(Sales) AS Total_Sales
FROM orders
GROUP BY City
ORDER BY Total_Sales DESC
LIMIT 5;