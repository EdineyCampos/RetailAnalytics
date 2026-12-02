import pandas as pd

# Carregar a base original
df = pd.read_excel("data/Online Retail.xlsx")

print("Registros originais:", len(df))

# Remover duplicatas exatas
df = df.drop_duplicates()

print("Registros após remoção:", len(df))

# Preencher descrições ausentes
df["Description"] = df["Description"].fillna("Not informed")
# Identificar pedidos cancelados
cancelled = df["InvoiceNo"].astype(str).str.startswith("C")

# Separar vendas válidas
sales = df[
    (df["Quantity"] > 0) &
    (df["UnitPrice"] > 0) &
    (~cancelled)
].copy()

# Separar demais transações
other_transactions = df.loc[~df.index.isin(sales.index)].copy()

print("Registros de vendas:", len(sales))
print("Demais transações:", len(other_transactions))
# Calcular o valor de cada registro de venda
sales["Revenue"] = (
    sales["Quantity"] * sales["UnitPrice"]
).round(2)

# Visualizar o faturamento bruto
print("\nFaturamento bruto total:")
print(f"£ {sales['Revenue'].sum():,.2f}")
# Exportar os dados tratados
sales.to_csv("data/sales_cleaned.csv", index=False)

# Preservar as demais transações
other_transactions.to_csv(
    "data/other_transactions.csv", index=False
)

print("\nArquivos exportados com sucesso!")