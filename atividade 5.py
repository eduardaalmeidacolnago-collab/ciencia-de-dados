<<<<<<< HEAD
import pandas as pd

df = pd.read_csv("estoque.csv")

filtro = df[df["Preco_Unitario"] > 500]

print(filtro)

=======
import pandas as pd

df = pd.read_csv("estoque.csv")

filtro = df[df["Preco_Unitario"] > 500]

print(filtro)

>>>>>>> 75d08bf2915e7f473a6634b296b2fc5b03c0f619
filtro.to_csv("hardware_alto_custo.csv", index=False)