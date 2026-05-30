from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

super_admin_menu = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text="📊 Statistika va Tahlil"),
            KeyboardButton(text="👥 Foydalanuvchilar (CRM)"),
        ],
        [
            KeyboardButton(text="📨 Xabar yuborish"),
            KeyboardButton(text="👮‍♂️ Adminlar boshqaruvi"), 
        ],
    ],
    resize_keyboard=True
)

regular_admin_menu = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text="📊 Statistika va Tahlil"),
            KeyboardButton(text="👥 Foydalanuvchilar (CRM)"),
        ],
        [
            KeyboardButton(text="📨 Xabar yuborish"),
        ],
    ],
    resize_keyboard=True
)