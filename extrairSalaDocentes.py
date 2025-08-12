import re
import requests
from bs4 import BeautifulSoup

# URL da página
url = "https://inf.ufg.br/p/30163-corpo-docente"

# Obter o conteúdo da página
response = requests.get(url)
html_content = response.text

# Criar um objeto BeautifulSoup
soup = BeautifulSoup(html_content, 'html.parser')

# Encontrar todas as tags div com strong contendo "Sala:"
sala_tags = soup.find_all('div', string=re.compile(r'Sala:'))

# Extrair os números da sala
sala_numeros = [tag.strong.next_sibling.strip() for tag in sala_tags]

# Imprimir os resultados
for sala_numero in sala_numeros:
    print("Número da Sala:", sala_numero)
