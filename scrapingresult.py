from bs4 import BeautifulSoup
from tabulate import tabulate

# Lee el archivo HTML
nombre_archivo_html = 'train4.html'
with open(nombre_archivo_html, 'r') as file:
    html = file.read()

# Parsea el HTML con BeautifulSoup
soup = BeautifulSoup(html, 'html.parser')

# Encuentra las tablas en el HTML
tablas = soup.find_all('table')

# Crea una lista para almacenar los datos de la tabla
data_tabla = []

# Itera sobre las tablas y extrae los datos de cada celda
for tabla in tablas:
    filas = tabla.find_all('tr')
    for fila in filas:
        celdas = fila.find_all(['th', 'td'])
        fila_datos = [celda.text.strip() for celda in celdas]
        data_tabla.append(fila_datos)

# Imprime los datos como una tabla utilizando tabulate
print(tabulate(data_tabla, headers="firstrow", tablefmt="pretty"))
