from pymongo import MongoClient

class AnimalShelter:
    def __init__(self, user, password):
        USER = user
        PASS = password
        HOST = 'nv-desktop-services.apporto.com'
        PORT = 33796  # port from instructions
        AUTH_DB = 'admin'
        DB = 'AAC'
        COL = 'animals'

        try:
            self.client = MongoClient(f'mongodb://{USER}:{PASS}@{HOST}:{PORT}/?authSource={AUTH_DB}')
            self.database = self.client[DB]
            self.collection = self.database[COL]
        except Exception as e:
            print(f"Connection error: {e}")

    def create(self, data):
        if data is None or not isinstance(data, dict) or not data:
            print("Error: Invalid data to insert")
            return False
        try:
            result = self.collection.insert_one(data)
            return result.acknowledged
        except Exception as e:
            print(f"Insert error: {e}")
            return False

    def read(self, query):
        if query is None or not isinstance(query, dict):
            print("Error: Invalid query")
            return []
        try:
            cursor = self.collection.find(query)
            return list(cursor)
        except Exception as e:
            print(f"Read error: {e}")
            return []

    def update(self, query, new_data):
        if query is None or new_data is None:
            print("Error: Query and update data must not be None")
            return 0
        try:
            result = self.collection.update_many(query, {"$set": new_data})
            return result.modified_count
        except Exception as e:
            print(f"Update error: {e}")
            return 0

    def delete(self, query):
        if query is None:
            print("Error: Query must not be None")
            return 0
        try:
            result = self.collection.delete_many(query)
            return result.deleted_count
        except Exception as e:
            print(f"Delete error: {e}")
            return 0
