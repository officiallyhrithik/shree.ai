import os
from dotenv import load_dotenv

load_dotenv()

APP_NAME = "SHREE AI"
VERSION = "1.0.0"

AI_API_KEY = os.getenv("AI_API_KEY", "")
AI_MODEL = os.getenv("AI_MODEL", "gpt-5.6-luna")

MEMORY_FILE = "data/memory.json"
HISTORY_FILE = "data/history.json"
