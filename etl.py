import os
import psycopg
import json
from dotenv import load_dotenv
from psycopg.rows import dict_row

load_dotenv()

with psycopg.connect(
    dbname=os.getenv('DB_NAME'),
    user=os.getenv('DB_USER'),
    password=os.getenv('DB_PASSWORD'),
    host=os.getenv('DB_HOST'),
    port=os.getenv('DB_PORT'),
) as conn:
    with conn.cursor(row_factory=dict_row) as cur:
        cur.execute('SELECT * FROM projetos;')
        projetos = cur.fetchall()

def projetos_formatados_concluidos(lista):
    projetos_limpos = []
    for projeto in lista:
        status_formatado = projeto['status'].upper().strip()
        valor_float = float(projeto['valor'])

        if valor_float > 0 and status_formatado == 'CONCLUIDO':
            formatado = projeto['titulo'].title().strip()
            nova_nota = {                               
                'titulo': formatado,
                'valor': valor_float,
                'status': status_formatado
            }
            projetos_limpos.append(nova_nota)

    return projetos_limpos                
                                                                                             

resultado = projetos_formatados_concluidos(projetos)
print(f"{'titulo':<35} | {'valor':>12} | {'status':<10}")
print('-' * 63)

for p in resultado:
    print(f"{p['titulo']:<35} | R$ {p['valor']:>9.2f} | {p['status']:<10}")

with open('projetos_concluido.json', 'w', encoding='utf-8') as f:
    json.dump(resultado, f, ensure_ascii=False, indent=4)