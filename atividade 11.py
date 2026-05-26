<<<<<<< HEAD
import pandas as pd

# Ler o arquivo CSV
df = pd.read_csv("incidentes.csv")

# Contar quantas vezes cada incidente aparece
ranking = df["Tipo_Incidente"].value_counts()

# Exibir no terminal
print(ranking)

# Exportar para CSV
ranking.to_csv("volumetria_seguranca.csv")

=======
import pandas as pd

# Ler o arquivo CSV
df = pd.read_csv("incidentes.csv")

# Contar quantas vezes cada incidente aparece
ranking = df["Tipo_Incidente"].value_counts()

# Exibir no terminal
print(ranking)

# Exportar para CSV
ranking.to_csv("volumetria_seguranca.csv")

>>>>>>> 75d08bf2915e7f473a6634b296b2fc5b03c0f619
print("\nArquivo 'volumetria_seguranca.csv' salvo com sucesso!")