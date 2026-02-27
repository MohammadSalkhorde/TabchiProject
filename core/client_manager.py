import os
from pyrogram import Client
from database.models import Session, Account

class ClientManager:
    def __init__(self, session_path="sessions/"):
        self.session_path = session_path
        self.active_clients = {}

    async def create_client(self, phone, api_id, api_hash, proxy=None):
        session_name = f"{self.session_path}{phone}"
        client = Client(session_name, api_id=api_id, api_hash=api_hash, proxy=proxy)
        return client

    async def get_client(self, phone):
        if phone in self.active_clients:
            return self.active_clients[phone]
        
        db_session = Session()
        acc = db_session.query(Account).filter_by(phone=phone).first()
        db_session.close()
        
        if acc:
            client = Client(f"{self.session_path}{acc.phone}", api_id=acc.api_id, api_hash=acc.api_hash)
            await client.start()
            self.active_clients[phone] = client
            return client
        return None

    async def stop_all(self):
        for client in self.active_clients.values():
            await client.stop()
        self.active_clients.clear()