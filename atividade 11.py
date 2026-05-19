import pandas as pd

# Ler o arquivo CSV
df = pd.read_csv("incidentes.csv")

# Contar quantas vezes cada incidente aparece
ranking = df["Tipo_Incidente"].value_counts()

# Exibir no terminal
print(ranking)

# Exportar para CSV
ranking.to_csv("volumetria_seguranca.csv")

print("\nArquivo 'volumetria_seguranca.csv' salvo com sucesso!")