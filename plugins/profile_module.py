import random
import string
from pyrogram import Client
from database.models import Session, Account

class ProfileManager:
    names = ["Reza", "Amir", "Saeed", "Ali", "Mohammad", "Hassan"]
    last_names = ["Ahmadi", "Mohammadi", "Hashemi", "Zare", "Piri"]
    bios = ["Digital Marketer", "Crypto Trader", "Life is short", "Focus on goals"]

    @staticmethod
    async def setup_account(client: Client):
        first_name = random.choice(ProfileManager.names)
        last_name = random.choice(ProfileManager.last_names)
        bio = random.choice(ProfileManager.bios)
        
        # تنظیم نام و بیو
        await client.update_profile(first_name=first_name, last_name=last_name, bio=bio)
        
        # ساخت یوزرنیم تصادفی
        random_suffix = "".join(random.choices(string.ascii_lowercase + string.digits, k=5))
        username = f"{first_name.lower()}_{random_suffix}"
        
        try:
            await client.set_username(username)
        except:
            pass # اگر یوزرنیم پر بود یا خطا داد

    @staticmethod
    async def set_random_photo(client: Client, photo_path: str):
        # این متد نیاز دارد که یک پوشه عکس داشته باشید و به صورت تصادفی یکی را آپلود کند
        await client.set_profile_photo(photo=photo_path)