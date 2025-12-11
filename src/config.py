import os

from dotenv import load_dotenv

load_dotenv()

# _______________DATABASE CONFIGURATION_______________
DATABASE = os.getenv("DATABASE", "default_db")
DB_HOST = os.getenv("DB_HOST", "localhost")
DB_USER = os.getenv("DB_USER", "user")
DB_PASSWORD = os.getenv("DB_PASSWORD", "password")
DB_PORT = os.getenv("DB_PORT", "5432")

DATA_FILE_PATH = os.getenv("DATA_FILE_PATH")

DATABASE_URL = (
    f"postgresql+asyncpg://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DATABASE}"
)

# _______________AI CLIENT CONFIGURATION_______________
YANDEX_CLOUD_FOLDER = os.getenv("YANDEX_CLOUD_FOLDER")
YANDEX_CLOUD_MODEL = os.getenv("YANDEX_CLOUD_MODEL")
YANDEX_CLOUD_API_KEY = os.getenv("YANDEX_CLOUD_API_KEY")
INSTRUCTIONS_FILE_PATH = os.getenv("INSTRUCTIONS_FILE_PATH")
with open(INSTRUCTIONS_FILE_PATH, "r", encoding="utf-8") as file:
    INSTRUCTIONS = file.read()

# _______________TELEGRAM BOT CONFIGURATION_______________
BOT_TOKEN = os.getenv("BOT_TOKEN")
