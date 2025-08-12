# Codigo para extrair o links das imagnes dos docentes no site do INF
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

# URL da página
url = "https://inf.ufg.br/p/30163-corpo-docente"

# Obter o conteúdo HTML da página
response = requests.get(url)
soup = BeautifulSoup(response.text, 'html.parser')

# Encontrar todas as tags de imagem ('img') com as extensões 'jpeg' e 'jpg'
valid_extensions = ('.jpeg', '.jpg')
image_links = [img['src'] for img in soup.find_all('img', src=True) if img['src'].lower().endswith(valid_extensions)]

# Fazer o join dos links relativos com o URL base
image_links = [urljoin(url, link) for link in image_links]

# Imprimir os links encontrados
for link in image_links:
    print(link)
