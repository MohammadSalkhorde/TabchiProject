import os
from dotenv import load_dotenv

load_dotenv()

# اطلاعات اصلی ربات مدیریت
API_ID = int(os.getenv("API_ID", "12345"))
API_HASH = os.getenv("API_HASH", "your_hash")
BOT_TOKEN = os.getenv("BOT_TOKEN", "your_token")

# آیدی عددی ادمین‌ها
ADMIN_IDS = [12345678, 87654321]

# مسیرها
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SESSION_DIR = os.path.join(BASE_DIR, "sessions")
DATABASE_PATH = os.path.join(BASE_DIR, "database", "tabchi.db")

# ساخت پوشه سشن اگه نبود
if not os.path.exists(SESSION_DIR):
    os.makedirs(SESSION_DIR)

# تنظیمات پیش‌فرض تبچی
DEFAULT_SEND_INTERVAL = 30  # ثانیه
DEFAULT_JOIN_INTERVAL = 60  # ثانیه
MAX_JOIN_PER_DAY = 50       # سقف جوین روزانه برای هر اکانت