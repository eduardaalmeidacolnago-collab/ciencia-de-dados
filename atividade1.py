import pandas as pd

# Criando o dicionário
dicionario = {
    "Fruta": ["Maçã", "Banana", "Uva", "Laranja", "Morango"],
    "Quantidade": [10, 8, 15, 6, 20],
    "Preco": [5, 3, 12, 4, 15]
}

# Convertendo para DataFrame
tabela = pd.DataFrame(dicionario)
print(tabela)