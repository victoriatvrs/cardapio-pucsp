from bs4 import BeautifulSoup
import re

CAMPI = {'marques': "gaveta1", 'sorocaba': "gaveta2", 'monte': "gaveta3"}
MESES = {"janeiro": 1, "fevereiro": 2, "março": 3, "abril": 4, "maio": 5, "junho": 6, "julho": 7, "agosto": 8, "setembro": 9, "outubro": 10, "novembro": 11, "dezembro": 12}

def read_file():
    # TODO: replace with a function to read the site, for developing reasons started as a file to be read
    with open('site.html', 'r', encoding='utf-8') as file:
        content = file.read()

    return content

def get_campi(html, opcao):
    gaveta_id = CAMPI.get(opcao)
    if gaveta_id is None:
        print("Campus não encontrado")
        return None
    soup = BeautifulSoup(html, "html.parser")
    bloco_id = soup.find("div", id=gaveta_id)
    return bloco_id

def get_mesano(bloco_id):
    h3 = bloco_id.find("h3").get_text().lower()
    mes_num = None
    for key in MESES:
        if key in h3:
            mes_num = MESES[key] # mesma coisa que MESES.get(key)
            break
    ano = re.search(r"\d{4}", h3) # r"\d{4}": r = raw string, \d = numero de 0 a 9, {4} = padrao com 4 \d seguidos
    ano_num = None
    if ano is not None: 
        ano_num = int(ano.group()) # int() = transforma em int, .group() = extrai a string do ano
    return mes_num, ano_num

