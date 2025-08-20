from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.by import By
from bs4 import BeautifulSoup
from selenium.webdriver.support import expected_conditions as EC

caminho_webdriver = 'C:/Users/Administrator/Documents/PROJETOS/PROGRAMA DE PREÇo SUPERMERCADO/chromedriver-win64/chromedriver.exe'
chrome_options = webdriver.ChromeOptions()
chrome_options.add_argument('--headless')
chrome_options.add_argument('--no-sandbox')

navegador = webdriver.Chrome(options=chrome_options)

url = 'https://www.atacadao.com.br/s?q=arroz&sort=score_desc&page=0'
navegador.get(url)


html_content = navegador.page_source

navegador.quit()

soup = BeautifulSoup(html_content, 'html.parser')
    
nome_produtos = soup.find_all('h3', title = True, class_='overflow-hidden text-ellipsis -webkit-box -webkit-line-clamp-3 -webkit-box-orient-vertical font-normal text-[13px] text-neutral-500')
for nome in nome_produtos:
    print(nome.text.strip())



