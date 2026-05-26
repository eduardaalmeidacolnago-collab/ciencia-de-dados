import sqlite3
import time

def criar_estrutura_inicial():
    nome_banco = "projeto_grupoX.db"
    conn = sqlite3.connect(nome_banco)
    cursor = conn.cursor()
    
    # 50 colunas numéricas categorizadas para Máquinas Modernas
    colunas = [
        "id INTEGER PRIMARY KEY AUTOINCREMENT",
        "timestamp REAL",
        "codigo_status INTEGER"
    ]
    
    # Gerando as colunas de sensores (16 térmicos, 16 mecânicos, 16 elétricos)
    colunas += [f"sensor_temp_{i} REAL" for i in range(1, 17)]
    colunas += [f"sensor_vib_{i} REAL" for i in range(1, 17)]
    colunas += [f"sensor_elec_{i} REAL" for i in range(1, 17)]
    
    query_tabela = f"CREATE TABLE IF NOT EXISTS telemetria_maquina_moderna ({', '.join(colunas)});"
    cursor.execute(query_tabela)
    
    # Inserindo exatamente 5 registros iniciais de teste
    for i in range(5):
        dados = [time.time(), 200] + [65.2 + i]*16 + [0.02 * i]*16 + [220.5 + i]*16
        placeholders = ", ".join(["?"] * 50)
        cursor.execute(f"INSERT INTO telemetria_maquina_moderna VALUES (NULL, {placeholders})", dados)
        time.sleep(0.1)
        
    conn.commit()
    conn.close()
    print(f"🎉 Fase 1 Concluída! Banco '{nome_banco}' criado com 5 registros.")

if __name__ == "__main__":
    criar_estrutura_inicial()