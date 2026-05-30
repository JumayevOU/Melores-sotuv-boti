from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from aiogram.utils.keyboard import InlineKeyboardBuilder
from data.config import SUPER_ADMIN_ID
from handlers.admin.admins_management import show_admin_list
from handlers.admin.mailing import show_mailing_menu

router = Router()

@router.message(F.text == "👥 Foydalanuvchilar (CRM)")
async def crm_section(message: Message):
    text = (
        "📇 <b>MIJOZLAR BAZASI (CRM)</b>\n\n"
        "Bu bo'limda siz har bir foydalanuvchi haqida shaxsiy ma'lumot olishingiz mumkin.\n\n"
        "🔍 <b>Qidiruv tartibi:</b>\n"
        "Pastdagi tugmani bosib, mijozning <b>ID raqamini</b>, <b>Username</b>ni yoki <b>Telefon raqamini</b> yuboring."
    )
    
    builder = InlineKeyboardBuilder()
    builder.button(text="🔎 ID orqali izlash", callback_data="crm_search_id")
    builder.button(text="🔎 Username orqali", callback_data="crm_search_username")
    builder.button(text="📞 Tel orqali izlash", callback_data="crm_search_phone")
    builder.button(text="⭐️ VIP mijozlar", callback_data="crm_filter_vip")
    builder.adjust(2)

    await message.answer(text, reply_markup=builder.as_markup())


@router.message(F.text == "📨 Xabar yuborish")
async def mailing_section(message: Message):
    await show_mailing_menu(message)


@router.message(F.text == "👮‍♂️ Adminlar boshqaruvi")
async def admin_management_section(message: Message):
    if message.from_user.id != SUPER_ADMIN_ID:
        await message.answer("⛔️ <b>Sizda bu bo'limga kirish huquqi yo'q.</b>")
        return
    await show_admin_list(message)

@router.callback_query(F.data.endswith("_back"))
async def go_back_handler(call: CallbackQuery):
    await call.message.delete()
    await call.message.answer("🏠 <b>Asosiy menyu:</b>", reply_markup=None)