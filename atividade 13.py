import pandas as pd

# Ler o arquivo CSV
df = pd.read_csv("data_center.csv")

# Filtrar servidores acima de 75°C
alertas = df[df["Temperatura_C"] > 75]

# Exibir no terminal
print("SERVIDORES EM ESTADO CRÍTICO:\n")
print(alertas)

# Exportar para CSV
alertas.to_csv("alertas_manutencao.csv", index=False)

print("\nArquivo 'alertas_manutencao.csv' salvo com sucesso!")