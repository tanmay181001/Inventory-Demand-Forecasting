
WITH product_summary AS (
    SELECT
        StockCode,
        MAX(Description) AS ProductName,
        SUM(Quantity) AS TotalUnitsSold,
        ROUND(SUM(Revenue), 2) AS TotalRevenue,
        COUNT(DISTINCT Invoice) AS TotalOrders
    FROM retail_sales
    GROUP BY StockCode
)
SELECT
    *,
    DENSE_RANK() OVER (
        ORDER BY TotalUnitsSold DESC
    ) AS DemandRank
FROM product_summary
ORDER BY DemandRank, StockCode
LIMIT 20;
