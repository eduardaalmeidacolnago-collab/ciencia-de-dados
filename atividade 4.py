<<<<<<< HEAD
import pandas as pd

dados = {
    "Filial": ["Palmas", "Goiânia", "Brasília", "São Paulo", "Rio de Janeiro"],
    "Usuarios_Ativos": [10, 15, 20, 25, 30]
}

df = pd.DataFrame(dados)

df["Custo_Total_R$"] = 15 * df["Usuarios_Ativos"] + 80

print(df)

=======
import pandas as pd

dados = {
    "Filial": ["Palmas", "Goiânia", "Brasília", "São Paulo", "Rio de Janeiro"],
    "Usuarios_Ativos": [10, 15, 20, 25, 30]
}

df = pd.DataFrame(dados)

df["Custo_Total_R$"] = 15 * df["Usuarios_Ativos"] + 80

print(df)

>>>>>>> 75d08bf2915e7f473a6634b296b2fc5b03c0f619
df.to_csv("custo_licenciamento.csv", index=False)