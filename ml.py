import requests
import json
from bs4 import BeautifulSoup
import pandas as pd
import time
url_basr = "https://www.buscape.com.br/celular/samsung?page="
headers = {
    "User-Agent": "Mozilla/5.0 (Linux; Android 14) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Mobile Safari/537.36",
    "Accept": "application/json",
    "Accept-Language": "pt-BR,pt;q=0.9,en;q=0.8",
}


produtos1 = []
for x in range(1,4):
	url = f"{url_basr}{x}"
	request = requests.get(url, headers=headers).text
	bs = BeautifulSoup(request, "html.parser")
	scripts_com_dados = [s for s in bs.find_all("script") if s.string and '"hits"' in s.string]
	dados = json.loads(scripts_com_dados[-1].string)
	produtos = dados["props"]["initialReduxState"]["hits"]["hits"]
	df = pd.DataFrame(produtos)
	df_limpo = df[["name", "price"]].rename(columns={
		"name": "nome do produto",
		"price": "preço"
	})
	produtos1.extend(produtos)
	time.sleep(1.5)
df_final = pd.DataFrame(produtos1)
print(df_final.to_string(index=False, justify="right"))
pg = input("deseja salvar em csv? ")
if pg.strip() == "sim":
	print("salvando...")
	time.sleep(10)
	df_final.to_csv("preço dos celulares.csv", index=False)
	print("salvo!")
else:
	print("")
