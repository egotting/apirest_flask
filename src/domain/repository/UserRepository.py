from pymongo import MongoClient
from src.domain.model.User import User

connection_url = "mongodb://admin:admin@mongodb:27017/"
client = MongoClient(connection_url)
db = client["Users"]
my_collection = db["user_collection"]


def add(user: User):
    my_collection.insert_one(user.to_dict())


def update(user_id: int, user: User):
    my_collection.find_one_and_update({'_id': user_id}, {'$set': user.to_dict()})


def get_by_id(user_id: int):
    return my_collection.find_one({"_id": user_id})


def get():
    users = my_collection.find()
    for user in users:
        return user
    return None


def delete(user_id: int):
    my_collection.delete_one({"_id": user_id})
