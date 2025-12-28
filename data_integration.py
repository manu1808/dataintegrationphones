from bs4 import BeautifulSoup
from tabulate import tabulate
import pandas as pd
import json
import matplotlib.pyplot as plt
from pymongo import MongoClient 

################################################## - CSV - ##########################################################

# Renombrar columnas del CSV
def renombrar_columnas_csv():
    data1 = pd.read_csv('train1.csv')

    print("\nColumnas antes de renombrar:")
    print(data1.columns)

    # Renombrar las columnas del DataFrame
    nuevos_nombres1 = {
        'battery_power': 'Bateria (mAh)',
        'blue': 'Bluetooth',
        'clock_speed': 'Velocidad del procesador(gHz)'
    }

    data1 = data1.rename(columns=nuevos_nombres1)

    # Mostrar las columnas después de renombrar 
    print("\nColumnas después de renombrar:")
    print(data1.columns)

    # Detección de valores nulos
    print("\nValores nulos en el CSV:")
    print(data1.isnull().sum())

    # Detección de valores atípicos (con histogramas para algunas columnas)
    columnas_atipicas = ['Bateria (mAh)', 'Bluetooth', 'Velocidad del procesador(gHz)']
    for col in columnas_atipicas:
        plt.figure(figsize=(6, 4))
        plt.hist(data1[col], bins=30, edgecolor='black')
        plt.title(f'Histograma de {col}')
        plt.xlabel(col)
        plt.ylabel('Frecuencia')
        plt.show()

    return data1

################################################## - HTML - ##########################################################

# Función para procesar un archivo HTML
def procesar_archivo_html(nombre_archivo_html):
    with open(nombre_archivo_html, 'r') as file:
        html = file.read()

    # Web scraping del archivo HTML para obtener datos de una tabla
    soup = BeautifulSoup(html, 'html.parser')
    tabla = soup.find('table')  # Encuentra la primera tabla en el HTML (ajusta esto según la estructura HTML)

    # Extrae los datos de la tabla (solo como ejemplo)
    data_tabla = []
    if tabla:
        filas = tabla.find_all('tr')
        for fila in filas:
            celdas = fila.find_all(['th', 'td'])
            fila_datos = [celda.text.strip() for celda in celdas]
            data_tabla.append(fila_datos)

    # Supongamos que tienes data_tabla resultante del scraping
    data_html = pd.DataFrame(data_tabla[1:], columns=data_tabla[0])

    # Mostrar las columnas antes de renombrar
    print("\nColumnas antes de renombrar:")
    print(data_html.columns)

    # Renombrar columnas del DataFrame del HTML
    nuevos_nombres_html = {
        'fc': 'Calidad camara frontal (mp)',
        'four_g': '4G',
        'int_memory': 'Almacenamiento (GB)'
    }

    data_html = data_html.rename(columns=nuevos_nombres_html)

    # Mostrar las columnas después de renombrarlas
    print("\nColumnas después de renombrar:")
    print(data_html.columns)

    # Detección de valores nulos
    print("\nValores nulos en el HTML:")
    print(data_html.isnull().sum())

    # Detección de valores atípicos (histogramas, gráficos, etc.)
    columnas_atipicas_html = ['Calidad camara frontal (mp)', '4G', 'Almacenamiento (GB)']  # Ejemplo de columnas para detectar valores atípicos

    for col in columnas_atipicas_html:
        plt.figure(figsize=(6, 4))
        plt.hist(data_html[col], bins=30, edgecolor='black')
        plt.title(f'Histograma de {col}')
        plt.xlabel(col)
        plt.ylabel('Frecuencia')
        plt.show()

    return data_html

################################################## - XLSX - ##########################################################

# Renombrar columnas del archivo XLSX
def renombrar_columnas_xlsx():
    datos_xlsx = pd.read_excel('train2.xlsx')

    print("\nNombres de columnas del archivo XLSX antes de la transformación:")
    print(datos_xlsx.columns.tolist())

    # Renombrar las columnas del DataFrame
    nuevos_nombres_xlsx = {
        'm_dep': 'Ancho (cm)',
        'mobile_wt': 'Peso (g)',
        'n_cores': 'Cantidad de cores del procesador',
        'pc': 'Calidad camara trasera (mp)',
        'px_height': 'Resolucion pantalla alto (px)',
        'px_width': 'Resolucion pantalla ancho (px)',
        'ram': 'Memoria RAM (MB)',
    }

    datos_xlsx = datos_xlsx.rename(columns=nuevos_nombres_xlsx)

    # Mostrar las columnas después de renombrar
    print("\nNombres de columnas del archivo XLSX después de la transformación:")
    print(datos_xlsx.columns.tolist())

    # Detección de valores nulos
    print("\nValores nulos en el archivo XLSX:")
    print(datos_xlsx.isnull().sum())

    # Detección de valores atípicos (con histogramas para algunas columnas)
    columnas_atipicas_xlsx = ['Cantidad de cores del procesador', 'Calidad camara trasera (mp)', 'Memoria RAM (MB)']
    for col in columnas_atipicas_xlsx:
        plt.figure(figsize=(6, 4))
        plt.hist(datos_xlsx[col], bins=30, edgecolor='black')
        plt.title(f'Histograma de {col}')
        plt.xlabel(col)
        plt.ylabel('Frecuencia')
        plt.show()

    return datos_xlsx

################################################## - JSON - ##########################################################

# Renombrar columnas del archivo JSON
def obtener_datos_desde_mongodb_json():
    cliente = MongoClient('localhost', 27017)
    db = cliente['TRAIN3'] 
    collection = db['train3']  
    cursor = collection.find()
    datos_json = pd.DataFrame(list(cursor))
    
    # Mostrar los primeros registros obtenidos desde MongoDB local
    print("\nPrimeros registros obtenidos desde MongoDB local:")
    print(datos_json.head())
    
    # Realizar el resto de operaciones de transformación de datos y análisis aquí
    # Renombrar columnas, detectar valores nulos, atípicos, etc.
    
    print("\nNombres de claves del archivo JSON antes de la transformación:")
    print(list(datos_json.columns))

    nuevos_nombres_json = {
        'sc_h': 'Altura de la pantalla (cm)',
        'sc_w': 'Ancho de la pantalla (cm)',
        'talk_time': 'Horas de llamada',
        'three_g': '3G',
        'touch_screen': 'Pantalla tactil',
        'wifi': 'Wi-Fi',
        'price_range': 'Rango de precio',
    }

    datos_json = datos_json.rename(columns=nuevos_nombres_json)

    print("\nNombres de claves del archivo JSON después de la transformación:")
    print(list(datos_json.columns))

    # Detección de valores nulos
    print("\nValores nulos en el archivo JSON:")
    print(datos_json.isnull().sum())

    # Detección de valores atípicos (en este caso, histogramas para algunas claves)
    columnas_atipicas_json = ['Pantalla tactil', 'Wi-Fi', 'Rango de precio']
    for col in columnas_atipicas_json:
        valores = datos_json[col]
        plt.figure(figsize=(6, 4))
        plt.hist(valores, bins=30, edgecolor='black')
        plt.title(f'Histograma de {col}')
        plt.xlabel(col)
        plt.ylabel('Frecuencia')
        plt.show()

    return datos_json

################################################## - TRANSFORMACIÓN - ##########################################################

# Llamar a las funciones para renombrar las columnas en cada archivo
# Llamar a la función para procesar el archivo HTML
data1_renombrado = renombrar_columnas_csv()
nombre_archivo_html = 'train4.html'
data_html_procesado = procesar_archivo_html(nombre_archivo_html)
datos_xlsx_renombrado = renombrar_columnas_xlsx()
datos_json_desde_mongodb = obtener_datos_desde_mongodb_json()

# Función para eliminar columnas no utilizadas
def eliminar_columnas_no_utilizadas(dataframe, columnas_atipicas):
    columnas_a_eliminar = [col for col in dataframe.columns if col not in columnas_atipicas]
    dataframe = dataframe.drop(columns=columnas_a_eliminar)
    return dataframe

# Eliminar columnas no utilizadas en cada DataFrame después de las transformaciones
columnas_atipicas_csv = ['ID', 'Bateria (mAh)', 'Velocidad del procesador(gHz)']
data1_renombrado = eliminar_columnas_no_utilizadas(data1_renombrado, columnas_atipicas_csv)

columnas_atipicas_xlsx = ['ID', 'Cantidad de cores del procesador', 'Calidad camara trasera (mp)', 'Memoria RAM (MB)']
datos_xlsx_renombrado = eliminar_columnas_no_utilizadas(datos_xlsx_renombrado, columnas_atipicas_xlsx)

columnas_atipicas_json = ['ID', 'Pantalla tactil', 'Wi-Fi', 'Rango de precio']
# Convertir los nombres de las claves de las columnas a nombres de columnas en DataFrame
nombres_columnas_json = list(datos_json_desde_mongodb.columns)
datos_json_desde_mongodb = pd.DataFrame(datos_json_desde_mongodb, columns=nombres_columnas_json)
datos_json_desde_mongodb = eliminar_columnas_no_utilizadas(datos_json_desde_mongodb, columnas_atipicas_json)

columnas_atipicas_html = ['ID', 'Almacenamiento (GB)']
data_html_procesado = eliminar_columnas_no_utilizadas(data_html_procesado, columnas_atipicas_html)

# Imprimir los primeros registros después de eliminar columnas no utilizadas
print("\nDataframe luego de eliminar columnas no utilizadas - CSV:")
print(data1_renombrado.head())

print("\nDataframe luego de eliminar columnas no utilizadas - HTML:")
print(data_html_procesado.head())

print("\nDataframe luego de eliminar columnas no utilizadas - XLSX:")
print(datos_xlsx_renombrado.head())

print("\nDataframe luego de eliminar columnas no utilizadas - JSON:")
print(datos_json_desde_mongodb.head())

################################################## - INTEGRACION - ##########################################################

# Convertir la columna 'ID' a tipo int en todos los DataFrames
data_html_procesado['ID'] = data_html_procesado['ID'].astype(int)
datos_xlsx_renombrado['ID'] = datos_xlsx_renombrado['ID'].astype(int)
datos_json_desde_mongodb['ID'] = datos_json_desde_mongodb['ID'].astype(int)

# Unir los DataFrames usando la columna 'ID'
merged_df = data1_renombrado.merge(data_html_procesado, on='ID', how='outer')
merged_df = merged_df.merge(datos_xlsx_renombrado, on='ID', how='outer')
merged_df = merged_df.merge(datos_json_desde_mongodb, on='ID', how='outer')

# Imprimir los primeros registros del DataFrame fusionado
print("\nDataFrame fusionado:")
print(merged_df.head())

# Guardar el DataFrame fusionado en un archivo CSV
merged_df.to_csv('data_fusionada_total.csv', index=False)
