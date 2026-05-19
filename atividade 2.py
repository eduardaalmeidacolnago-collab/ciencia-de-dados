import pandas as pd

# O Desafio: Fazer a leitura do arquivo externo .csv
# O comando pd.read_csv() lê o arquivo e já o converte automaticamente em um DataFrame
df_funcionarios = pd.read_csv("funcionarios.csv")

# Exibir a tabela completa e organizada no terminal
print("=== TABELA DE FUNCIONÁRIOS ===")
print(df_funcionarios)