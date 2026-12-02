import sqlite3
import pandas as pd

# Conectar ao banco de dados
conn = sqlite3.connect("data/retail.db")

# Calcular os principais indicadores
query = """
SELECT
    ROUND(SUM(Revenue), 2) AS TotalRevenue,
    COUNT(DISTINCT InvoiceNo) AS TotalOrders,
    COUNT(DISTINCT CustomerID) AS TotalCustomers,
    SUM(Quantity) AS TotalUnits,
    ROUND(
        SUM(Revenue) / COUNT(DISTINCT InvoiceNo), 2
    ) AS AverageTicket
FROM sales;
"""

result = pd.read_sql_query(query, conn)

print(result.to_string(index=False))

# Analisar o faturamento mensal
query_monthly = """
SELECT
    STRFTIME('%Y-%m', InvoiceDate) AS Month,
    ROUND(SUM(Revenue), 2) AS Revenue,
    COUNT(DISTINCT InvoiceNo) AS Orders
FROM sales
GROUP BY Month
ORDER BY Month;
"""

monthly = pd.read_sql_query(query_monthly, conn)

print("\nDesempenho mensal:")
print(monthly.to_string(index=False))

# Analisar o faturamento por país
query_countries = """
SELECT
    Country,
    ROUND(SUM(Revenue), 2) AS Revenue,
    COUNT(DISTINCT InvoiceNo) AS Orders,
    ROUND(
        100.0 * SUM(Revenue) /
        (SELECT SUM(Revenue) FROM sales), 2
    ) AS RevenueShare
FROM sales
GROUP BY Country
ORDER BY Revenue DESC
LIMIT 10;
"""

countries = pd.read_sql_query(query_countries, conn)

print("\nTop 10 países por faturamento:")
print(countries.to_string(index=False))

# Analisar os produtos por faturamento
query_products = """
SELECT
    StockCode,
    MAX(Description) AS Product,
    SUM(Quantity) AS UnitsSold,
    ROUND(SUM(Revenue), 2) AS Revenue
FROM sales
WHERE StockCode GLOB '[0-9]*'
GROUP BY StockCode
ORDER BY Revenue DESC
LIMIT 10;
"""

products = pd.read_sql_query(query_products, conn)

print("\nTop 10 produtos por faturamento:")
print(products.to_string(index=False))

# Analisar a recorrência dos clientes
query_customers = """
WITH CustomerOrders AS (
    SELECT
        CustomerID,
        COUNT(DISTINCT InvoiceNo) AS Orders
    FROM sales
    WHERE CustomerID IS NOT NULL
    GROUP BY CustomerID
)
SELECT
    COUNT(*) AS TotalCustomers,
    SUM(CASE WHEN Orders = 1 THEN 1 ELSE 0 END)
        AS OneTimeCustomers,
    SUM(CASE WHEN Orders > 1 THEN 1 ELSE 0 END)
        AS ReturningCustomers,
    ROUND(
        100.0 * SUM(
            CASE WHEN Orders > 1 THEN 1 ELSE 0 END
        ) / COUNT(*), 2
    ) AS RepeatPurchaseRate
FROM CustomerOrders;
"""

customers = pd.read_sql_query(query_customers, conn)

print("\nRecorrência dos clientes:")
print(customers.to_string(index=False))

# Criar pasta para os resultados
from pathlib import Path

Path("results").mkdir(exist_ok=True)

# Exportar os resultados das consultas SQL
result.to_csv("results/kpis.csv", index=False)
monthly.to_csv("results/monthly.csv", index=False)
countries.to_csv("results/countries.csv", index=False)
products.to_csv("results/products.csv", index=False)
customers.to_csv("results/customers.csv", index=False)

print("\nResultados exportados com sucesso!")

conn.close()