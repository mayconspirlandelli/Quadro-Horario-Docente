import pdfkit
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By


# Pagina do docentes
paginas = [

    'https://inf.ufg.br/p/39093-aldo-andre-diaz-salazar',

    # Adicione mais URLs conforme necessário
]

# Texto que você deseja verificar nas páginas
texto_alvo = "2024/1"

# Configura as opções do Chrome para executar em modo headless
chrome_options = Options()
chrome_options.add_argument('--headless')


# Função para verificar se o texto está presente em uma página, incluindo iframes
def verificar_texto_na_pagina(url):
    try:
        # Inicializa o driver do Selenium (você pode precisar baixar um driver específico para o seu navegador)
        # driver = webdriver.Chrome()  # Substitua pelo driver do seu navegador (por exemplo, Firefox, Edge, etc.)
        driver = webdriver.Chrome(chrome_options)

        # Abre a página
        driver.get(url)

        # Verifica se o texto alvo está presente na página principal
        if texto_alvo in driver.page_source:
            return True

        # Verifica iframes na página
        iframes = driver.find_elements(By.TAG_NAME, 'iframe')
        for iframe in iframes:
            driver.switch_to.frame(iframe)
            if texto_alvo in driver.page_source:
                return True
            driver.switch_to.default_content()

    except Exception as e:
        print(f"Erro ao verificar a página {url}: {str(e)}")
    finally:
        driver.quit()

    return False


# Loop através das páginas e verifica o texto
for pagina in paginas:
    if verificar_texto_na_pagina(pagina):
        print(f'A página {pagina} SIMMMM contém o texto "{texto_alvo}"')
        imprmirPDF(pagina)
    else:
        print(f'A página {pagina} não contém o texto "{texto_alvo}"')


def imprmirPDF(pagina):

    # Caminho para o arquivo PDF de saída
    output_path = pagina + 'pagina_convertida.pdf'

    # Configurações opcionais (pode ajustar conforme necessário)
    options = {
        'quiet': ''
    }

    # Converte a página web em PDF
    pdfkit.from_url(url_da_pagina, output_path, options=options)

    print(f"PDF gerado com sucesso em: {output_path}")



#Obter url do professor
#obter a url que esta na iframe com o quadro de horario
# gerar o pdf a partire da url do iframe
