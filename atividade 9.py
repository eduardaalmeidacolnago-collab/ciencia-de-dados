<<<<<<< HEAD
import pandas as pd

# Ler o arquivo CSV
df = pd.read_csv("chamados.csv")

# Encontrar maior e menor quantidade
maximo = df["Quantidade_Chamados"].max()
minimo = df["Quantidade_Chamados"].min()

# Exibir resultados
print(f"Pico máximo de chamados da semana: {maximo}")

=======
import pandas as pd

# Ler o arquivo CSV
df = pd.read_csv("chamados.csv")

# Encontrar maior e menor quantidade
maximo = df["Quantidade_Chamados"].max()
minimo = df["Quantidade_Chamados"].min()

# Exibir resultados
print(f"Pico máximo de chamados da semana: {maximo}")

>>>>>>> 75d08bf2915e7f473a6634b296b2fc5b03c0f619
print(f"Demanda mínima de chamados da semana: {minimo}")