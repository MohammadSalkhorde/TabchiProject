import os

API_ID = 1234567 # دریافت از my.telegram.org
API_HASH = "your_api_hash"
BOT_TOKEN = "your_bot_token"
ADMIN_IDS = [12345678, 87654321]

SESSION_DIR = "sessions/"
if not os.path.exists(SESSION_DIR):
    os.makedirs(SESSION_DIR)