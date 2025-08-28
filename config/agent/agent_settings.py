import os
from dotenv import load_dotenv

# Cargar variables de entorno desde .env
load_dotenv(override=True)

class Settings:
    API_KEY: str = os.getenv("GOOGLE_API_KEY", "")
    MODEL_NAME: str = "gemini-2.5-flash-preview-04-17"
    API_URL: str = "http://localhost:3000/api/"

settings = Settings()