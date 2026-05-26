import sqlite3
import random
import time

def popular_e_indexar():
    conn = sqlite3.connect("projeto_grupoX.db")
    cursor = conn.cursor()
    
    print("Gerando e inserindo 500 registros de telemetria realista...")
    timestamp_base = time.time()
    
    for i in range(500):
        # Avança 10 segundos a cada leitura do sensor
        ts = timestamp_base + (i * 10)
        # 200 = OK, 404 = Alerta, 500 = Falha Crítica
        status = random.choice([200, 200, 200, 404, 500]) 
        
        # Simulação de oscilação dos sensores da máquina moderna
        temps = [random.uniform(60.0, 85.0) for _ in range(16)]
        vibs = [random.uniform(0.01, 0.08) for _ in range(16)]
        elecs = [random.uniform(218.0, 222.0) for _ in range(16)]
        
        linha_dados = [ts, status] + temps + vibs + elecs
        placeholders = ", ".join(["?"] * 50)
        
        cursor.execute(f"INSERT INTO telemetria_maquina_moderna VALUES (NULL, {placeholders})", linha_dados)
    
    print("Criando os 3 índices de otimização no banco...")
    cursor.execute("CREATE INDEX IF NOT EXISTS idx_timestamp ON telemetria_maquina_moderna(timestamp);")
    cursor.execute("CREATE INDEX IF NOT EXISTS idx_codigo_status ON telemetria_maquina_moderna(codigo_status);")
    cursor.execute("CREATE INDEX IF NOT EXISTS idx_sensor_temp_1 ON telemetria_maquina_moderna(sensor_temp_1);")
    
    conn.commit()
    conn.close()
    print("📈 Fase 2 Concluída! 500 dados inseridos e índices criados.")

if __name__ == "__main__":
    popular_e_indexar()