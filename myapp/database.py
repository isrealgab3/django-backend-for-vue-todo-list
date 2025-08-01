from pymongo import MongoClient


client = MongoClient("mongodb://localhost:27017/")
database = client["vue_todo_app"]
todo_collection = database["user_and_collections"]

todo_collection.create_index("email", unique=True)