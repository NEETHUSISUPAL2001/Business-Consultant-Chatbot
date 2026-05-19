import pandas as pd
from pymongo import MongoClient

def load_csv_to_mongo():
    df = pd.read_csv('startup_funding.csv')
    client = MongoClient('mongodb://localhost:27017')
    db = client['fundwise']
    db.startup_funding.insert_many(df.to_dict('records'))