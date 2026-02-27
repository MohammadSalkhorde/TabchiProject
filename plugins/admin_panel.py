from pyrogram import Client, filters
from pyrogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from database.models import Session, Category, Account

@Client.on_message(filters.command("start") & filters.private)
async def main_menu(client, message):
    text = (
        "<b>💎 به پنل مدیریت هوشمند خوش آمدید</b>\n\n"
        "👤 ادمین عزیز، از منوی زیر برای کنترل سیستم استفاده کنید.\n"
        "وضعیت کلی سیستم: 🟢 عملیاتی"
    )
    buttons = [
        [
            InlineKeyboardButton("📂 مدیریت دسته‌ها", callback_data="manage_categories"),
            InlineKeyboardButton("➕ افزودن شماره", callback_data="add_account")
        ],
        [
            InlineKeyboardButton("📊 آمار کلی", callback_data="global_stats"),
            InlineKeyboardButton("⚙️ تنظیمات پیشرفته", callback_data="settings")
        ],
        [
            InlineKeyboardButton("🆘 پشتیبانی", url="https://t.me/your_id")
        ]
    ]
    await message.reply_text(text, reply_markup=InlineKeyboardMarkup(buttons))

@Client.on_callback_query(filters.regex("manage_categories"))
async def category_menu(client, callback_query):
    db_session = Session()
    categories = db_session.query(Category).all()
    db_session.close()
    
    text = "<b>📂 لیست دسته‌بندی‌های موجود:</b>\n\nانتخاب کنید:"
    buttons = []
    
    for cat in categories:
        icon = "⭐" if cat.type == "special" else "📁"
        buttons.append([InlineKeyboardButton(f"{icon} {cat.name}", callback_data=f"cat_{cat.id}")])
    
    buttons.append([InlineKeyboardButton("➕ ایجاد دسته جدید", callback_data="new_cat")])
    buttons.append([InlineKeyboardButton("🔙 بازگشت", callback_data="back_to_main")])
    
    await callback_query.edit_message_text(text, reply_markup=InlineKeyboardMarkup(buttons))