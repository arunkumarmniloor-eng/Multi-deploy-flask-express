from pymongo import MongoClient
from os import environ
MONGO_HOST = environ.get('MONGO_HOST', 'lolhost')
client = MongoClient(MONGO_HOST, 27017)
db = client['thor']
coll = db['names']