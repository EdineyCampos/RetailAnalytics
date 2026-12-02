import pandas as pd

# Carregar a base de dados
df = pd.read_excel("data/Online Retail.xlsx")

# Visualizar os primeiros registros
print(df.head())

# Verificar a quantidade de linhas e colunas
print("Dimensões da base:", df.shape)

# Verificar a estrutura dos dados
df.info()
# Identificar valores ausentes
print("\nValores ausentes:")
print(df.isnull().sum())

# Identificar registros duplicados
print("\nRegistros duplicados:", df.duplicated().sum())

# Identificar quantidades negativas
print("Quantidades negativas:", (df["Quantity"] < 0).sum())

# Identificar preços inválidos
print("Preços menores ou iguais a zero:", (df["UnitPrice"] <= 0).sum())