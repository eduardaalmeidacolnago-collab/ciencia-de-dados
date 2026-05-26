<<<<<<< HEAD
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

=======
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

>>>>>>> 75d08bf2915e7f473a6634b296b2fc5b03c0f619
print("\nArquivo 'auditoria_falhas_criticas.csv' salvo com sucesso!")