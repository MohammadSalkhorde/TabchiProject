from pyrogram import Client, filters
from pyrogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from database.models import Session, Account

@Client.on_callback_query(filters.regex(r"acc_details_(.+)"))
async def show_account_details(client, callback_query):
    phone = callback_query.matches[0].group(1)
    db = Session()
    acc = db.query(Account).filter_by(phone=phone).first()
    
    if not acc:
        await callback_query.answer("❌ اکانت یافت نشد", show_alert=True)
        return

    status_icon = {"ready": "🟢", "active": "⚡", "restricted": "🟠", "banned": "🔴"}.get(acc.status, "❓")
    
    text = (
        f"<b>{status_icon} جزئیات اکانت: {phone}</b>\n\n"
        f"📊 <b>آمار فعالیت:</b>\n"
        f"├ ارسال امروز: {acc.today_sends}\n"
        f"├ کل ارسال‌ها: {acc.total_sends}\n"
        f"├ جوین امروز: {acc.today_joins}\n"
        f"└ کل جوین‌ها: {acc.total_joins}\n\n"
        f"🛠 <b>وضعیت سلامت:</b> {acc.status.upper()}\n"
        f"🕒 آخرین چک: همین الان"
    )

    buttons = [
        [
            InlineKeyboardButton("🔄 چک مجدد سلامت", callback_data=f"check_{phone}"),
            InlineKeyboardButton("💤 استراحت", callback_data=f"sleep_{phone}")
        ],
        [
            InlineKeyboardButton("📂 تغییر دسته", callback_data=f"move_{phone}"),
            InlineKeyboardButton("🗑 حذف اکانت", callback_data=f"delete_{phone}")
        ],
        [InlineKeyboardButton("🔙 بازگشت به لیست", callback_data="manage_categories")]
    ]
    
    await callback_query.edit_message_text(text, reply_markup=InlineKeyboardMarkup(buttons))
    db.close()