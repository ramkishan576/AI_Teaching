import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    GEMINI_API_KEY: str = os.getenv("GEMINI_API_KEY")
    MONGODB_URI: str = os.getenv("MONGODB_URI")
    DB_NAME: str = os.getenv("DB_NAME", "ai_teaching_db")
    CHAT_COLLECTION: str = os.getenv("CHAT_COLLECTION", "user_chats")
    X_API_KEY: str = os.getenv("X_API_KEY")

settings = Settings()
