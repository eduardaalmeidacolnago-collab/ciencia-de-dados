<<<<<<< HEAD
import pandas as pd

df = pd.read_csv("funcionarios.csv")

filtro = df[df["Tempo_Empresa_Anos"] > 2]

print(filtro)

=======
import pandas as pd

df = pd.read_csv("funcionarios.csv")

filtro = df[df["Tempo_Empresa_Anos"] > 2]

print(filtro)

>>>>>>> 75d08bf2915e7f473a6634b296b2fc5b03c0f619
filtro.to_csv("funcionarios_auditoria.csv", index=False)