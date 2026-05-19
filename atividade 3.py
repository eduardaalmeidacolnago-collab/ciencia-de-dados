import pandas as pd

df = pd.read_csv("funcionarios.csv")

filtro = df[df["Tempo_Empresa_Anos"] > 2]

print(filtro)

filtro.to_csv("funcionarios_auditoria.csv", index=False)