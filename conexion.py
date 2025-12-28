from pymongo import MongoClient
import pandas as pd

uri = "mongodb://localhost:27017/"
cliente = MongoClient(uri)
db = cliente.TRAIN3
coleccion = db.train3
cursor = coleccion.find({})

df = pd.DataFrame(list(cursor))
print(df)

cliente.close()
