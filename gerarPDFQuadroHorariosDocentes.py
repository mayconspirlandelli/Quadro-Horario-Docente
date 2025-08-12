import requests
import pdfkit
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By

# Configura as opções do Chrome para executar em modo headless
chrome_options = Options()
chrome_options.add_argument('--headless')
texto_alvo = "2024/1"

class ObjetoURL:
    def __init__(self, nome, url):
        self.nome = nome
        self.url = url


def imprimirPDF(objetoURL):
    # Caminho para o arquivo PDF de saída
    output_path = objetoURL.nome + '.pdf'

    # Configurações opcionais (pode ajustar conforme necessário)
    # options = {
    #     'quiet': ''
    # }

    options = {
        'orientation': 'Landscape',
        'page-size': 'A4',
    }

    # Converte a página web em PDF
    pdfkit.from_url(objetoURL.url, output_path, options=options)

    print(f"PDF gerado com sucesso em: {output_path}")


def extract_name_docente(src):
    # Parte que você deseja remover
    parte_indesejada = "https://inf.ufg.br/p/"

    # Remove a parte indesejada
    nova_url = src.replace(parte_indesejada, "")
    return nova_url


# Função para verificar se o texto está presente em uma página, incluindo iframes
def extract_links_from_iframes(url):
    try:
        # Inicializa o driver do Selenium (você pode precisar baixar um driver específico para o seu navegador)
        # driver = webdriver.Chrome()  # Substitua pelo driver do seu navegador (por exemplo, Firefox, Edge, etc.)
        driver = webdriver.Chrome(chrome_options)

        # Abre a página
        driver.get(url)

        # Verifica iframes na página
        src = driver.find_element(By.TAG_NAME, 'iframe').get_attribute('src')
        if src and 'google.com/document' in src:
            objetoURL = ObjetoURL(nome=extract_name_docente(url), url=src)
            return objetoURL

    except Exception as e:
        print(f"Erro ao verificar a página {url}: {str(e)}")
    finally:
        driver.quit()

    return False


# Lista de URLs das páginas que você deseja verificar
# Pagina do docentes
paginas = [
    'https://inf.ufg.br/p/pagina-do-professor',

    # Adicione mais URLs conforme necessário
]

# Loop através das páginas e verifica o texto
for pagina in paginas:
    linkDocumento = extract_links_from_iframes(pagina)
    imprimirPDF(linkDocumento)
    print(f'A página {pagina}  impressa com sucesso')
