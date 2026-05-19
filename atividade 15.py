import pandas as pd

# Ler o arquivo CSV
df = pd.read_csv("logs_sistema.csv")

# Filtrar apenas falhas CRITICAL
falhas_criticas = df[df["Nivel"] == "CRITICAL"]

# Exibir no terminal
print("FALHAS CRÍTICAS ENCONTRADAS:\n")
print(falhas_criticas)

# Exportar para CSV
falhas_criticas.to_csv("auditoria_falhas_criticas.csv", index=False)

print("\nArquivo 'auditoria_falhas_criticas.csv' salvo com sucesso!")