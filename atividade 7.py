<<<<<<< HEAD
import pandas as pd

dados = {
    "Aluno": ["Ana", "Carlos", "Julia", "Pedro", "Marina"],
    "Nota_Logica": [8, 7, 9, 6, 10],
    "Nota_Python": [9, 8, 10, 7, 9]
}

df = pd.DataFrame(dados)

resumo = df.describe()

=======
import pandas as pd

dados = {
    "Aluno": ["Ana", "Carlos", "Julia", "Pedro", "Marina"],
    "Nota_Logica": [8, 7, 9, 6, 10],
    "Nota_Python": [9, 8, 10, 7, 9]
}

df = pd.DataFrame(dados)

resumo = df.describe()

>>>>>>> 75d08bf2915e7f473a6634b296b2fc5b03c0f619
print(resumo)