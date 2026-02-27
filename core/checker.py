import asyncio
from pyrogram import Client
from pyrogram.errors import FloodWait, UserDeactivated, SessionRevoked
from database.models import Session, Account

class AccountChecker:
    @staticmethod
    async def check_health(client: Client, acc_id: int):
        db_session = Session()
        acc = db_session.query(Account).get(acc_id)
        
        try:
            # ارسال پیام به @spambot برای چک کردن ریپورت
            async with client:
                await client.send_message("spambot", "/start")
                await asyncio.sleep(2)
                async for message in client.get_chat_history("spambot", limit=1):
                    if "safe" in message.text.lower():
                        acc.status = "ready"
                    else:
                        acc.status = "restricted"
        
        except (UserDeactivated, SessionRevoked):
            acc.status = "banned"
        except FloodWait as e:
            acc.status = "restricted"
            # می‌توان زمان Flood را هم ذخیره کرد
        except Exception:
            acc.status = "error"
            
        db_session.commit()
        db_session.close()