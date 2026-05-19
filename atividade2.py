import pandas as pd

file_path = "produtos.csv"

df_produtos = pd.read_csv(file_path)

print("Conteúdo do arquivo produtos.csv carregado no DataFrame:")
print(df_produtos)

print("\nInformações do DataFrame:")
df_produtos.info()