from pyrogram import Client, filters
from pyrogram.types import ForceReply
from database.models import Session, Account
import asyncio

# دیکشنری موقت برای نگه داشتن سشن‌های در حال ثبت‌نام
user_steps = {}

@Client.on_callback_query(filters.regex("add_account"))
async def step_1_phone(client, callback_query):
    await callback_query.message.reply_text(
        "☎️ لطفاً شماره موبایل را وارد کنید (مثال: +989123456789):",
        reply_markup=ForceReply(True)
    )

@Client.on_message(filters.private & filters.reply)
async def handle_auth(client, message):
    user_id = message.from_user.id
    text = message.text

    # مرحله اول: دریافت شماره و ارسال کد
    if "شماره موبایل را وارد کنید" in message.reply_to_message.text:
        phone = text.strip()
        temp_client = Client(f"sessions/{phone}", api_id=client.api_id, api_hash=client.api_hash)
        await temp_client.connect()
        
        try:
            code_hash = await temp_client.send_code(phone)
            user_steps[user_id] = {"phone": phone, "client": temp_client, "hash": code_hash.phone_code_hash}
            await message.reply_text(f"📩 کد تایید برای {phone} ارسال شد.\nلطفاً کد را اینجا بفرستید:", reply_markup=ForceReply(True))
        except Exception as e:
            await message.reply_text(f"❌ خطا: {e}")

    # مرحله دوم: دریافت کد و ورود نهایی
    elif "کد را اینجا بفرستید" in message.reply_to_message.text:
        step_data = user_steps.get(user_id)
        if not step_data: return
        
        try:
            await step_data["client"].sign_in(step_data["phone"], step_data["hash"], text.strip())
            
            # ذخیره در دیتابیس
            db = Session()
            new_acc = Account(
                phone=step_data["phone"],
                api_id=client.api_id,
                api_hash=client.api_hash,
                status="ready"
            )
            db.add(new_acc)
            db.commit()
            db.close()
            
            await message.reply_text("✅ اکانت با موفقیت لاگین و ذخیره شد!")
            await step_data["client"].disconnect()
            del user_steps[user_id]
            
        except Exception as e:
            await message.reply_text(f"❌ خطا در تایید کد: {e}")