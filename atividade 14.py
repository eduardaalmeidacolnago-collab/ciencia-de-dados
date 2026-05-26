<<<<<<< HEAD
import pandas as pd

# Criando o DataFrame
dados = {
    "Projeto": ["Sistema Web", "App Mobile", "Banco de Dados", "Dashboard BI"],
    "Valor_Contrato_R$": [25000, 18000, 15000, 22000],
    "Custo_Desenvolvimento_R$": [12000, 9000, 7000, 10000]
}

df = pd.DataFrame(dados)

# Calculando o lucro líquido
df["Lucro_Liquido_R$"] = (
    df["Valor_Contrato_R$"] - df["Custo_Desenvolvimento_R$"]
)

# Exibindo no terminal
print(df)

# Exportando para CSV
df.to_csv("lucratividade_projetos.csv", index=False)

=======
import pandas as pd

# Criando o DataFrame
dados = {
    "Projeto": ["Sistema Web", "App Mobile", "Banco de Dados", "Dashboard BI"],
    "Valor_Contrato_R$": [25000, 18000, 15000, 22000],
    "Custo_Desenvolvimento_R$": [12000, 9000, 7000, 10000]
}

df = pd.DataFrame(dados)

# Calculando o lucro líquido
df["Lucro_Liquido_R$"] = (
    df["Valor_Contrato_R$"] - df["Custo_Desenvolvimento_R$"]
)

# Exibindo no terminal
print(df)

# Exportando para CSV
df.to_csv("lucratividade_projetos.csv", index=False)

>>>>>>> 75d08bf2915e7f473a6634b296b2fc5b03c0f619
print("\nArquivo 'lucratividade_projetos.csv' salvo com sucesso!")