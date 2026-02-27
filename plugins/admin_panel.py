from pyrogram import Client, filters
from pyrogram.types import InlineKeyboardMarkup, InlineKeyboardButton, ForceReply
from database.models import Session, Category

def get_main_buttons():
    return InlineKeyboardMarkup([
        [
            InlineKeyboardButton("📂 مدیریت دسته‌ها", callback_data="manage_categories"),
            InlineKeyboardButton("➕ افزودن شماره", callback_data="add_account")
        ],
        [
            InlineKeyboardButton("📊 آمار کلی", callback_data="global_stats"),
            InlineKeyboardButton("⚙️ تنظیمات پیشرفته", callback_data="settings")
        ]
    ])

@Client.on_message(filters.command("start") & filters.private)
async def start_cmd(client, message):
    text = "<b>💎 به پنل مدیریت هوشمند خوش آمدید</b>\n\nلطفاً یک گزینه را انتخاب کنید:"
    await message.reply_text(text, reply_markup=get_main_buttons())

@Client.on_callback_query(filters.regex("back_to_main"))
async def back_to_main(client, callback_query):
    text = "<b>💎 به پنل مدیریت هوشمند خوش آمدید</b>\n\nلطفاً یک گزینه را انتخاب کنید:"
    await callback_query.edit_message_text(text, reply_markup=get_main_buttons())

@Client.on_callback_query(filters.regex("manage_categories"))
async def category_menu(client, callback_query):
    db_session = Session()
    categories = db_session.query(Category).all()
    db_session.close()
    
    text = "<b>📂 لیست دسته‌بندی‌ها:</b>"
    buttons = []
    for cat in categories:
        buttons.append([InlineKeyboardButton(f"📁 {cat.name}", callback_data=f"cat_{cat.id}")])
    
    buttons.append([InlineKeyboardButton("➕ ایجاد دسته جدید", callback_data="new_cat")])
    buttons.append([InlineKeyboardButton("🔙 بازگشت", callback_data="back_to_main")])
    await callback_query.edit_message_text(text, reply_markup=InlineKeyboardMarkup(buttons))