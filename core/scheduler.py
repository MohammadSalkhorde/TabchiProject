from apscheduler.schedulers.asyncio import AsyncIOScheduler
from database.models import Session, Account
from utils.logger import logger

class SystemScheduler:
    def __init__(self, client_manager):
        self.scheduler = AsyncIOScheduler()
        self.client_manager = client_manager

    async def reset_daily_stats(self):
        db = Session()
        try:
            db.query(Account).update({Account.today_sends: 0, Account.today_joins: 0})
            db.commit()
            logger.info("Daily statistics reset successfully.")
        except Exception as e:
            logger.error(f"Failed to reset stats: {e}")
        finally:
            db.close()

    def start(self):
        self.scheduler.add_job(self.reset_daily_stats, 'cron', hour=0, minute=0)
        self.scheduler.start()