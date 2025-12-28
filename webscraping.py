import requests
from bs4 import BeautifulSoup

url = 'https://www.kaggle.com/datasets/iabhishekofficial/mobile-price-classification?select=test.csv'  # Reemplaza con la URL del sitio web que deseas escrapear

# Realizar la solicitud HTTP
response = requests.get(url)

# Verificar si la solicitud fue exitosa (código de estado 200)
if response.status_code == 200:
    # Analizar el contenido HTML
    soup = BeautifulSoup(response.text, 'html.parser')

    # Encontrar los elementos que contienen los títulos de las noticias (esto puede variar según la estructura HTML de la página)
    titles = soup.find_all('div', class_='sc-lcUlUk bKihvq')  # Ejemplo: h2 con la clase 'news-title'

    # Imprimir los títulos de las noticias
    for title in titles:
        print(title.text)
else:
    print('Error al realizar la solicitud HTTP')
