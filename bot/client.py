import os
from dotenv import load_dotenv
from telethon import TelegramClient

load_dotenv()

API_ID = int(os.environ["TG_API_ID"])
API_HASH = os.environ["TG_API_HASH"]
BOT_TOKEN = os.environ["TG_BOT_TOKEN"]

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SESSION_PATH = os.path.join(BASE_DIR, "sessions", "bot_session")
os.makedirs(os.path.join(BASE_DIR, "sessions"), exist_ok=True)

client = TelegramClient(SESSION_PATH, API_ID, API_HASH)