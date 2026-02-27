from pyrogram import Client
from config import BOT_TOKEN, API_ID, API_HASH
from core.client_manager import ClientManager
from core.task_manager import TaskManager

class TabchiBot(Client):
    def __init__(self):
        super().__init__(
            "admin_bot",
            api_id=API_ID,
            api_hash=API_HASH,
            bot_token=BOT_TOKEN,
            plugins=dict(root="plugins")
        )
        self.client_manager = ClientManager()
        self.task_manager = TaskManager(self.client_manager)

    async def start(self):
        await super().start()
        print("--- Smart Tabchi Admin Bot Started ---")

    async def stop(self, *args):
        await self.client_manager.stop_all()
        await super().stop()

if __name__ == "__main__":
    app = TabchiBot()
    app.run()