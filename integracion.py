from pymongo import MongoClient
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px

# Establecer la conexión a la base de datos MongoDB
cliente = MongoClient('localhost', 27017)
db = cliente['DATA_CELULARES']
collection = db['data_final']

# Realizar la consulta a la colección 'data_final' de MongoDB
cursor = collection.find()

# Convertir los resultados del cursor a un DataFrame de Pandas
data_mongo = pd.DataFrame(list(cursor))

# Seleccionar las columnas a analizar y la columna 'Rango de precio' si existe
columnas_analisis = ['Bateria (mAh)', 'Velocidad del procesador(gHz)', 'Almacenamiento (GB)',
                     'Cantidad de cores del procesador', 'Calidad camara trasera (mp)',
                     'Memoria RAM (MB)', 'Pantalla tactil', 'Wi-Fi', 'Rango de precio']

# Verificar si la columna 'Rango de precio' está presente en los datos
if 'Rango de precio' in data_mongo.columns:
    # Gráficos con Matplotlib y Seaborn
    plt.figure(figsize=(16, 10))

    # Boxplots con Seaborn
    for i, columna in enumerate(columnas_analisis[:-1], start=1):
        plt.subplot(3, 3, i)
        sns.boxplot(x='Rango de precio', y=columna, data=data_mongo)
        plt.title(f'{columna} vs Rango de precio')
        plt.xlabel('Rango de precio')
        plt.ylabel(columna)

    plt.tight_layout()
    plt.show()

    # Gráfico de dispersión con Seaborn
    plt.figure(figsize=(12, 8))
    columnas_dispersión = ['Bateria (mAh)', 'Memoria RAM (MB)', 'Velocidad del procesador(gHz)', 'Almacenamiento (GB)']
    for i, columna in enumerate(columnas_dispersión, start=1):
        plt.subplot(2, 2, i)
        sns.scatterplot(x=columna, y='Rango de precio', data=data_mongo)
        plt.title(f'{columna} vs Rango de precio')
        plt.xlabel(columna)
        plt.ylabel('Rango de precio')

    plt.tight_layout()
    plt.show()

    # Gráfico de barras con Seaborn
    plt.figure(figsize=(8, 6))
    sns.countplot(x='Rango de precio', data=data_mongo)
    plt.title('Cantidad de celulares por rango de precio')
    plt.xlabel('Rango de precio')
    plt.ylabel('Cantidad de celulares')

    plt.tight_layout()
    plt.show()

    # Gráficos interactivos con Plotly
    # Boxplot interactivo utilizando Plotly
    fig = px.box(data_mongo, x='Rango de precio', y='Bateria (mAh)', title='Bateria (mAh) vs Rango de precio')
    fig.update_traces(marker=dict(color='royalblue'))
    fig.show()

    # Gráfico de dispersión interactivo para algunas columnas seleccionadas con Plotly
    fig = px.scatter(data_mongo, x='Memoria RAM (MB)', y='Almacenamiento (GB)', color='Rango de precio',
                     title='Memoria RAM vs Almacenamiento por Rango de precio')
    fig.show()

    # Gráfico de barras interactivo para la cantidad de celulares en cada rango de precio con Plotly
    fig = px.histogram(data_mongo, x='Rango de precio', title='Cantidad de celulares por rango de precio')
    fig.update_traces(marker=dict(color='skyblue', line=dict(color='black', width=1)))
    fig.show()

else:
    print("La columna 'Rango de precio' no está presente en los datos consultados de MongoDB.")
