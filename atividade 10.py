<<<<<<< HEAD
import pandas as pd

# Criando o DataFrame
dados = {
    "Provedor": ["CloudMax", "DataSky", "MegaCloud"],
    "Preco_Mensal_R$": [120, 200, 150],
    "Espaco_GB": [500, 1000, 750]
}

df = pd.DataFrame(dados)

# Criando a nova coluna
df["Custo_Por_GB_R$"] = df["Preco_Mensal_R$"] / df["Espaco_GB"]

# Exibindo no terminal
print(df)

# Exportando para CSV
df.to_csv("analise_nuvem.csv", index=False)

=======
import pandas as pd

# Criando o DataFrame
dados = {
    "Provedor": ["CloudMax", "DataSky", "MegaCloud"],
    "Preco_Mensal_R$": [120, 200, 150],
    "Espaco_GB": [500, 1000, 750]
}

df = pd.DataFrame(dados)

# Criando a nova coluna
df["Custo_Por_GB_R$"] = df["Preco_Mensal_R$"] / df["Espaco_GB"]

# Exibindo no terminal
print(df)

# Exportando para CSV
df.to_csv("analise_nuvem.csv", index=False)

>>>>>>> 75d08bf2915e7f473a6634b296b2fc5b03c0f619
print("\nArquivo 'analise_nuvem.csv' salvo com sucesso!")