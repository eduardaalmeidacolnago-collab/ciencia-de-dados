import pandas as pd

# Criando o DataFrame
dados = {
    "Trimestre": ["T1", "T2", "T3", "T4"],
    "Novos_Projetos": [2, 4, 3, 5]
}

df = pd.DataFrame(dados)

# Aplicando a equação linear
df["Faturamento_Previsto_R$"] = 1200 * df["Novos_Projetos"] + 5000

# Exibindo no terminal
print(df)

# Salvando em CSV
df.to_csv("previsao_faturamento.csv", index=False)

print("\nArquivo 'previsao_faturamento.csv' salvo com sucesso!")