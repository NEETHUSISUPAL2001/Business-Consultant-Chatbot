from pymongo import MongoClient

def get_funding_collection():
    client = MongoClient("mongodb://localhost:27017/")
    db = client["fundwise"]
    return db["funding_data"]

def get_chat_logs_collection():
    client = MongoClient("mongodb://localhost:27017/")
    db = client["fundwise"]
    return db["chat_logs"]
