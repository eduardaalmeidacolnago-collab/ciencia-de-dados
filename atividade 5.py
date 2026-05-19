import pandas as pd

df = pd.read_csv("estoque.csv")

filtro = df[df["Preco_Unitario"] > 500]

print(filtro)

filtro.to_csv("hardware_alto_custo.csv", index=False)