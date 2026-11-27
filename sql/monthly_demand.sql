
SELECT
    StockCode,
    MAX(Description) AS ProductName,
    strftime('%Y-%m', InvoiceDate) AS Month,
    SUM(Quantity) AS MonthlyDemand,
    ROUND(SUM(Revenue), 2) AS MonthlyRevenue,
    COUNT(DISTINCT Invoice) AS MonthlyOrders
FROM retail_sales
GROUP BY
    StockCode,
    strftime('%Y-%m', InvoiceDate)
ORDER BY
    StockCode,
    Month;
