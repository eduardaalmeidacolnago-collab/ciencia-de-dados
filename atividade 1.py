<<<<<<< HEAD
import pandas as pd

# 1. Criação do dicionário (O que fazer)
dados_equipamentos = {
    "ID_Equipamento": [101, 102, 103, 104, 105],
    "Processador": ["Intel i5", "Intel i7", "AMD Ryzen 5", "Intel i9", "AMD Ryzen 7"],
    "Memoria_RAM_GB": [8, 16, 8, 32, 16],
    "Setor": ["Financeiro", "TI", "RH", "Engenharia", "Marketing"]
}

# 2. Converter o dicionário num DataFrame (O Desafio - Parte 1)
df = pd.DataFrame(dados_equipamentos)

# Exibe o DataFrame no ecrã para conferência
print("DataFrame criado com sucesso:")
print(df)

# 3. Exportar para um arquivo CSV (O Desafio - Parte 2)
# O parâmetro index=False remove a coluna de índices numérica automática
df.to_csv("inventario_ti.csv", index=False)

=======
import pandas as pd

# 1. Criação do dicionário (O que fazer)
dados_equipamentos = {
    "ID_Equipamento": [101, 102, 103, 104, 105],
    "Processador": ["Intel i5", "Intel i7", "AMD Ryzen 5", "Intel i9", "AMD Ryzen 7"],
    "Memoria_RAM_GB": [8, 16, 8, 32, 16],
    "Setor": ["Financeiro", "TI", "RH", "Engenharia", "Marketing"]
}

# 2. Converter o dicionário num DataFrame (O Desafio - Parte 1)
df = pd.DataFrame(dados_equipamentos)

# Exibe o DataFrame no ecrã para conferência
print("DataFrame criado com sucesso:")
print(df)

# 3. Exportar para um arquivo CSV (O Desafio - Parte 2)
# O parâmetro index=False remove a coluna de índices numérica automática
df.to_csv("inventario_ti.csv", index=False)

>>>>>>> 75d08bf2915e7f473a6634b296b2fc5b03c0f619
print("\nFicheiro 'inventario_ti.csv' gerado com sucesso!")