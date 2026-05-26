import pandas as pd

# Abrir a base de dados
academia = pd.read_csv("academia.csv")

# Mostrar as 3 primeiras linhas
print(academia.head(3))

# Mostrar os nomes das colunas
print(academia.columns)