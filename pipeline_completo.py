import pandas as pd
import json
import requests

def limpar_json(obj):
    if isinstance(obj, dict):
        return {k.strip(): limpar_json(v) for k, v in obj.items()}
    if isinstance(obj, list):
        return [limpar_json(i) for i in obj]
    if isinstance(obj, str):
        return obj.strip()
    return obj

headers = {
    "User-Agent": "Mozilla/5.0 (Linux; Android 14) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Mobile Safari/537.36",
    "Accept": "application/json",
    "Accept-Language": "pt-BR,pt;q=0.9,en;q=0.8",
}

def buscar_limpar(codigo, nome_arquivo):
    url = f"https://servicodados.ibge.gov.br/api/v1/localidades/municipios/{codigo}/distritos"
    request = requests.get(url, headers=headers,  timeout=30).json()
    if not request:
        raise ValueError(f'erro ao acessar {codigo}')
    dados = limpar_json(request)
    with open(nome_arquivo, 'w', encoding='utf-8') as arq:
        json.dump(dados, arq, ensure_ascii=False)
    df = pd.DataFrame(dados)
    df['sigla'] = df['municipio'].apply(lambda m: m.get('microrregiao', {}).get('mesorregiao', {}).get('UF', {}).get('sigla', 'N/A'))
    df['nome do distrito'] = df['nome']
    df['nome do municipio'] = df['municipio'].apply(lambda x: x.get('nome'))
    return df[['nome do municipio', 'sigla', 'nome do distrito']]


pergunta1 = input('insira o codigo do IBGE: ')
pergunta2 = input("insira o nome do arquivo que será criado: ")
try:
    df_sp = buscar_limpar(pergunta1, pergunta2)
except ValueError as erro:
    print(f"Erro: {erro}")
    raise SystemExit(1)
print(df_sp)