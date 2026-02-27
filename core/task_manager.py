import asyncio
import random
from database.models import Session, Account, Category
from utils.anti_spam import AntiSpam
from utils.logger import logger

class TaskManager:
    def __init__(self, client_manager):
        self.client_manager = client_manager
        self.tasks = {}

    async def start_category_task(self, category_id):
        if category_id in self.tasks:
            return
        self.tasks[category_id] = True
        asyncio.create_task(self._category_loop(category_id))

    async def _category_loop(self, category_id):
        while category_id in self.tasks:
            db_session = Session()
            cat = db_session.query(Category).get(category_id)
            if not cat or not cat.is_active:
                db_session.close()
                break
            
            accounts = db_session.query(Account).filter_by(category_id=category_id, status='active').all()
            for acc in accounts:
                client = await self.client_manager.get_client(acc.phone)
                if client:
                    await self._process_account_actions(client, acc, cat)
                await asyncio.sleep(random.randint(5, 15))
            
            db_session.close()
            await asyncio.sleep(cat.send_interval)

    async def _process_account_actions(self, client, acc, cat):
        try:
            async for dialog in client.get_dialogs():
                if dialog.chat.type in ["group", "supergroup"]:
                    # استفاده از آنتی اسپم برای تغییر متن بنر
                    final_text = AntiSpam.randomize_text(cat.banner_text)
                    await client.send_message(dialog.chat.id, final_text)
                    
                    # آپدیت آمار در دیتابیس
                    acc.total_sends += 1
                    acc.today_sends += 1
                    # برای ذخیره آنی در هر ارسال (اختیاری برای دقت بالا)
                    # Session.object_session(acc).commit() 
                    
                    await asyncio.sleep(random.randint(3, 7))
        except Exception as e:
            logger.error(f"Error in account {acc.phone}: {e}")

    def stop_category_task(self, category_id):
        if category_id in self.tasks:
            del self.tasks[category_id]