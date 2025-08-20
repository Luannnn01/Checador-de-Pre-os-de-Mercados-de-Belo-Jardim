from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from bs4 import BeautifulSoup
import time
import re
import csv

service = Service()
chrome_options = webdriver.ChromeOptions()
#chrome_options.add_argument('--headless')
chrome_options.add_argument('--no-sandbox')


categorias = ['https://www.atacadao.com.br/bebidas',
              
]

dados_coletados = []

def scraping_page(navegador, url, is_first_page, categoria_nome):
    navegador.get(url)
    
    if is_first_page:
        print(f"Acessando a categoria: {categoria_nome}")
        try:
            text_box = navegador.find_element(By.CSS_SELECTOR, 'input[name="zipcode"]')
            text_box.send_keys('55250-000')  # Insere um CEP fictício para fechar o pop-up
            time.sleep(2)  # Espera um pouco para garantir que o texto foi inserido
        
            confirm_button = WebDriverWait(navegador, 15).until(
            EC.element_to_be_clickable((By.XPATH, "//button[text()='Confirmar']"))
            )
        
            # Clica no botão para confirmar o CEP
            confirm_button.click()
        
            print("Pop-up fechado com sucesso.")
            #espera um pouco para garantir que o pop-up foi fechado
            time.sleep(5)
     
    
        except Exception as e:
            print(f"Não foi possível interagir com o pop-up do CEP. Erro: {e}")
            
    try:
        # Agora espera até que os cards de produtos apareçam na página
        WebDriverWait(navegador, 15).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, "article.rounded-xl"))
     )
    except Exception as e:
        print(f"Não foi possível encontrar os produtos na página. Erro: {e}")
        return None

    # Pega o HTML completo após a espera
    html_content = navegador.page_source
    
     # Processa o HTML com o Beautiful Soup
    soup = BeautifulSoup(html_content, 'html.parser')

    # A busca agora usa a classe completa para ser mais precisa
    cards_de_produtos = soup.find_all('article', class_='relative flex flex-col h-full rounded-xl shadow-sm bg-[#fefefe] py-2')

    if not cards_de_produtos:
        print("Nenhum produto encontrado na lista.")
    else:
        print(f"Encontramos {len(cards_de_produtos)} produtos na página {url}!")
        for card in cards_de_produtos:
        # Encontra o nome do produto
            nome_elemento = card.find('h3', title=True)
            nome = nome_elemento['title'] if nome_elemento else "Nome não encontrado"

            # Encontra o preço do produto
            preco_elemento = card.find('div', class_='flex items-center flex-wrap')
            preco = preco_elemento.text.strip() if preco_elemento else "Preço não encontrado"

            produto_atual= {
                'categoria': categoria_nome,
                'nome': nome,
                'preco': preco
            }
            dados_coletados.append(produto_atual)
            
    last_page_number = 1
    pagination_links = soup.find_all('a', href=lambda href: href and "page=" in href)
    if pagination_links:
        page_numbers = [int(re.search(r'page=(\d+)', link['href']).group(1)) for link in pagination_links if re.search(r'page=(\d+)', link['href'])]
        if page_numbers:
            last_page_number = max(page_numbers)
            
    return soup, last_page_number

# Inicia o navegador e percorre as categorias
for url in categorias:   
    navegador = webdriver.Chrome(service=service, options=chrome_options)  
    categoria_nome = url.split('/')[-1]
    
    soup, last_page_number = scraping_page(navegador, url, True, categoria_nome)

    if last_page_number > 1:
        for page_num in range(2, last_page_number + 1):
            page_url = f"{url}?page={page_num}"
            scraping_page(navegador, page_url, is_first_page=False, categoria_nome=categoria_nome)

    navegador.quit()
 # Verifica se algum dado foi coletado e salva em um arquivo CSV   
if dados_coletados:
    with open('dados_coletados.csv', 'w', newline='', encoding='utf-8') as csvfile:
        fieldnames = ['categoria', 'nome', 'preco']
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        
        writer.writeheader()
        
        writer.writerows(dados_coletados)
        
        print("\nDados coletados e salvos em 'dados_coletados.csv'.")
else:
    print("\nNenhum dado foi coletado.")