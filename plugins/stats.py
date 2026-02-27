from pyrogram import Client, filters
from database.models import Session, Account

@Client.on_callback_query(filters.regex("global_stats"))
async def show_global_stats(client, callback_query):
    db = Session()
    total_accs = db.query(Account).count()
    active_accs = db.query(Account).filter_by(status='active').count()
    banned_accs = db.query(Account).filter_by(status='banned').count()
    
    text = (
        "<b>📊 آمار کلی ربات تبچی‌ساز</b>\n\n"
        f"👥 کل اکانت‌ها: {total_accs}\n"
        f"✅ اکانت‌های فعال: {active_accs}\n"
        f"🚫 اکانت‌های بن شده: {banned_accs}\n\n"
        "📈 کل ارسال‌های امروز سیستم: زیر مجموعه دیتابیس"
    )
    
    buttons = [[InlineKeyboardButton("🔙 بازگشت", callback_data="back_to_main")]]
    await callback_query.edit_message_text(text, reply_markup=InlineKeyboardMarkup(buttons))
    db.close()