from cgitb import strong

import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

# URL da página
url = "https://inf.ufg.br/p/30163-corpo-docente"

# Obter o conteúdo HTML da página
response = requests.get(url)
soup = BeautifulSoup(response.text, 'html.parser')

quote_elements = soup.find_all('div', class_='grade')
# for teste in quote_elements:
#     print(teste)

linksFotosValidas = 'files.cercomp.ufg.br/weby/up/1218/o/'
linksLattesValidos = 'http://lattes.cnpq.br/'

# Lista dos NOmes
listaDocentes = []

# Encontrar todas as tags de imagem ('img') com src contendo "files.cercomp.ufg.br/weby/up/1218/o/"
for quote_element in quote_elements:
    image_links = [img['src'] for img in
                   quote_element.find_all('img', src=lambda x: x and linksFotosValidas in x.lower())]
    lattes_links = [a['href'] for a in
                    quote_element.find_all('a', href=lambda x: x and linksLattesValidos in x.lower())]
    # nomes_docentes = quote_element.find_all('strong')

    # div_item_nome = soup.find('div', class_='item-nome')
    # strong_content = div_item_nome.find('strong').text if div_item_nome else None
    # strong_content = soup.find('div', class_='item-nome').find('strong').text

    div_item_nomes = quote_element.find_all('div', class_='item-nome')
    for strong in div_item_nomes:
        strong_content = strong.find('strong').text if strong else None
        print(strong_content)
        listaDocentes.append(strong_content)

    # div_item_nomes = quote_element.find('div', class_='item-nome').find('strong')

    for i in range(len(listaDocentes)):
       # print(image_links[i])
       # print(lattes_links[i])
       # print(listaDocentes[i])

        # Imprimir os links no formato desejado
        print(f"<li>\n"
          f"    <a href=\"{lattes_links[i]}\">\n"
          f"        <figure>\n"
          f"            <img src=\"{image_links[i]}\" alt='{listaDocentes[i]}'>\n"
          f"            <figcaption>{listaDocentes[i]}</figcaption>\n"
          f"        </figure>\n"
          f"    </a>\n"
          f"</li>\n")


# Fazer o join dos links relativos com o URL base
# image_links = [urljoin(url, link) for link in image_links]

# Imprimir os links encontrados
# for linkImage in image_links:
#     print(linkImage)

# Ober o links do lattes do docentes
# linksLattesValidos = 'http://lattes.cnpq.br/'
# lattes_links = [a['href'] for a in soup.find_all('a', href=lambda x: x and linksLattesValidos in x.lower())]

# for i in range(len(image_links)):
# print(linkImage[i])
#    print(lattes_links[i])
