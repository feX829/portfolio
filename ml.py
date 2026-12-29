import requests
import json
from bs4 import BeautifulSoup
import pandas as pd
import time
url_base = "https://www.buscape.com.br/celular/samsung?page="
headers = {
    "User-Agent": "Mozilla/5.0 (Linux; Android 14) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Mobile Safari/537.36",
    "Accept": "application/json",
    "Accept-Language": "pt-BR,pt;q=0.9,en;q=0.8",
}
produtos1 = []
for x in range(1, 7):
    url = f"{url_base}{x}"
    request = requests.get(url, headers=headers).text
    bs = BeautifulSoup(request, "html.parser")
    scripts_com_dados = [s for s in bs.find_all("script") if s.string and '"hits"' in s.string]
    dados = json.loads(scripts_com_dados[-1].string)
    produtos = dados["props"]["initialReduxState"]["hits"]["hits"]
    produtos1.extend(produtos)
    time.sleep(1.5)
df_final = pd.DataFrame(produtos1)
df_limpo = df_final[["name", "price"]].rename(columns={"name": "nome do produto", "price": "preço"})
print(df_limpo.to_string(index=False))
pergunta = input("salvar em csv? ")
if pergunta.strip() == "sim":
    df_limpo.to_csv("preço dos celulares.csv", index=False)
else:
    print("")