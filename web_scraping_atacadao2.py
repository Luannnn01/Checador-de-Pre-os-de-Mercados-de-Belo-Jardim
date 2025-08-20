import requests
from bs4 import BeautifulSoup

url = "https://www.atacadao.com.br/"
resposta = requests.get(url)
#print (resposta)

if resposta.status_code == 200:
    conteudo_html = resposta.text
    
    soup = BeautifulSoup(conteudo_html, 'html.parser')
    
    print("o título da página é:", soup.title.string)
    
    nomes = soup.find_all('h3', title = True)
    for nome in nomes:
        
        nome_produto = produto['title']
        print(nome_produto)




