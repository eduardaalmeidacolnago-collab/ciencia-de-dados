import pandas as pd

# Criando o DataFrame
dados = {
    "Funcionario": ["Ana", "Carlos", "Marina", "Joao"],
    "Horas_Dedicadas": [4, 6, 8, 10]
}

df = pd.DataFrame(dados)

# Calculando a nota projetada
df["Nota_Projetada"] = 0.5 * df["Horas_Dedicadas"] + 2

# Exibindo no terminal
print(df)

# Exportando para CSV
df.to_csv("resultado_certificacoes.csv", index=False)

print("\nArquivo 'resultado_certificacoes.csv' salvo com sucesso!")