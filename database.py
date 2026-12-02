import pandas as pd
import sqlite3

# Carregar os dados tratados
sales = pd.read_csv(
    "data/sales_cleaned.csv",
    dtype={
        "InvoiceNo": str,
        "StockCode": str,
        "CustomerID": str
    }
)

# Criar o banco de dados SQLite
conn = sqlite3.connect("data/retail.db")

# Importar os dados para uma tabela SQL
sales.to_sql(
    "sales", conn, if_exists="replace", index=False
)

# Verificar a quantidade de registros importados
result = conn.execute("SELECT COUNT(*) FROM sales")
print("Registros no banco:", result.fetchone()[0])

# Encerrar a conexão
conn.close()

print("Banco de dados criado com sucesso!")