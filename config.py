import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    SECRET_KEY = os.getenv("FLASK_SECRET_KEY", "dev-secret-key")
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
    TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")
    GEMINI_MODEL = "gemini-3.5-flash-lite"

    UPLOAD_FOLDER = os.path.join(os.path.dirname(__file__), "uploads")
    ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg", "webp"}

    TRUSTED_DOMAINS = [
        "kompas.com",
        "detik.com",
        "cnnindonesia.com",
        "antaranews.com",
        "tempo.co",
        "turnbackhoax.id"
    ]