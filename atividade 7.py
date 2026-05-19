import pandas as pd

dados = {
    "Aluno": ["Ana", "Carlos", "Julia", "Pedro", "Marina"],
    "Nota_Logica": [8, 7, 9, 6, 10],
    "Nota_Python": [9, 8, 10, 7, 9]
}

df = pd.DataFrame(dados)

resumo = df.describe()

print(resumo)