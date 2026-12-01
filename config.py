import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    PORT = int(os.getenv("PORT", "5000"))
    MONGODB_URI = os.getenv("MONGODB_URI", "")
    MONGODB_DATABASE = os.getenv("MONGODB_DATABASE", "green_bengaluru")
    ADMIN_API_KEY = os.getenv("ADMIN_API_KEY", "change-this-in-production")
