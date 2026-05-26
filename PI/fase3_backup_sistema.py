import sqlite3
import csv
import sys

def executar_backup_csv():
    banco = "projeto_grupoX.db"
    arquivo_csv = "backup_telemetria.csv"
    
    try:
        print(f"Tentando estabelecer conexão segura com {banco}...")
        conn = sqlite3.connect(banco)
        cursor = conn.cursor()
        
        # Tenta buscar os dados da tabela
        cursor.execute("SELECT * FROM telemetria_maquina_moderna")
        linhas = cursor.fetchall()
        
        # Coleta dinamicamente os nomes das colunas para o cabeçalho do arquivo
        colunas = [desc[0] for desc in cursor.description]
        
        print(f"Gerando arquivo de exportação física: {arquivo_csv}...")
        with open(arquivo_csv, mode='w', newline='', encoding='utf-8') as f:
            escritor = csv.writer(f)
            escritor.writerow(colunas)  # Grava o cabeçalho
            escritor.writerows(linhas)  # Grava as linhas de dados
            
        print(f"🛡️ Fase 3 Concluída! Backup exportado com sucesso. Total: {len(linhas)} registros.")
        
    except sqlite3.OperationalError as e:
        print(f"❌ Erro Operacional: A tabela ou o arquivo não foram encontrados. Certifique-se de rodar a Fase 1 e 2 antes. Detalhes: {e}", file=sys.stderr)
    except sqlite3.Error as e:
        print(f"❌ Erro interno do mecanismo SQLite: {e}", file=sys.stderr)
    except Exception as e:
        print(f"❌ Ocorreu um erro inesperado no sistema: {e}", file=sys.stderr)
    finally:
        # Garante o fechamento da conexão mesmo se o script falhar no meio do caminho
        if 'conn' in locals():
            conn.close()

if __name__ == "__main__":
    executar_backup_csv()