import pandas as pd

# Ler o arquivo CSV
df = pd.read_csv("chamados.csv")

# Encontrar maior e menor quantidade
maximo = df["Quantidade_Chamados"].max()
minimo = df["Quantidade_Chamados"].min()

# Exibir resultados
print(f"Pico máximo de chamados da semana: {maximo}")

print(f"Demanda mínima de chamados da semana: {minimo}")