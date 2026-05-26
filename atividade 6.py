<<<<<<< HEAD
import pandas as pd

df = pd.read_csv("trafego_rede.csv")

media = df["Consumo_GB"].mean()

=======
import pandas as pd

df = pd.read_csv("trafego_rede.csv")

media = df["Consumo_GB"].mean()

>>>>>>> 75d08bf2915e7f473a6634b296b2fc5b03c0f619
print(f"Média de consumo: {media:.2f} GB")