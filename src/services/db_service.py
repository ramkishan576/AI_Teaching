from pymongo import MongoClient
from datetime import datetime
from src.core.config import settings

class DatabaseService:
    def __init__(self):
        self.client = None
        self.db = None
        self.chats = None
    
    def _connect(self):
        if self.client is None:
            self.client = MongoClient(
                settings.MONGODB_URI,
                tls=True,
                tlsAllowInvalidCertificates=True,
                serverSelectionTimeoutMS=5000
            )
            self.db = self.client[settings.DB_NAME]
            self.chats = self.db[settings.CHAT_COLLECTION]
    
    def save_chat(self, user_id: str, message: str, response: str, image_name: str = None):
        self._connect()
        chat_doc = {
            "user_id": user_id,
            "message": message,
            "response": response,
            "image_name": image_name,
            "timestamp": datetime.utcnow()
        }
        self.chats.insert_one(chat_doc)
    
    def get_user_history(self, user_id: str, limit: int = 50):
        self._connect()
        return list(self.chats.find({"user_id": user_id}).sort("timestamp", -1).limit(limit))

db_service = DatabaseService()
