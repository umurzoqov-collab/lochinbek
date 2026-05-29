"""
👑 Admin handlerlari
"""

import logging
from aiogram import Router, F
from aiogram.types import Message
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.filters import Command

from config import ADMIN_IDS
from database.db import get_user, set_user_role
from keyboards.kb import admin_menu_keyboard

router = Router()
logger = logging.getLogger(__name__)


class AdminState(StatesGroup):
    waiting_for_cashier_id = State()
    waiting_for_remove_cashier_id = State()


def is_admin(user_id: int) -> bool:
    return user_id in ADMIN_IDS


# ===================== ADMIN PANEL =====================

@router.message(F.text == "👑 Admin Paneli")
@router.message(Command("admin"))
async def admin_panel(message: Message, state: FSMContext):
    await state.clear()
    if not is_admin(message.from_user.id):
        await message.answer("🚫 Sizda admin huquqi yo'q.")
        return
    
    await message.answer(
        "👑 *Admin Paneli*\n\nXizmatni tanlang:",
        reply_markup=admin_menu_keyboard(),
        parse_mode="Markdown"
    )


# ===================== ADD CASHIER =====================

@router.message(F.text == "➕ Kassir qo'shish")
async def add_cashier_start(message: Message, state: FSMContext):
    if not is_admin(message.from_user.id):
        return
    
    await message.answer(
        "👤 *Kassir qo'shish*\n\n"
        "Kassir bo'ladigan foydalanuvchining Telegram ID sini kiriting.\n\n"
        "💡 ID ni bilish uchun foydalanuvchi `@userinfobot` ga `/start` yozsin.",
        parse_mode="Markdown"
    )
    await state.set_state(AdminState.waiting_for_cashier_id)


@router.message(AdminState.waiting_for_cashier_id)
async def process_add_cashier(message: Message, state: FSMContext):
    try:
        user_id = int(message.text.strip())
    except ValueError:
        await message.answer("❌ Noto'g'ri ID. Faqat raqam kiriting.")
        return
    
    user = await get_user(user_id)
    if not user:
        await message.answer(
            f"⚠️ ID `{user_id}` bilan foydalanuvchi topilmadi.\n\n"
            "Foydalanuvchi avval botga `/start` bosishi kerak.",
            parse_mode="Markdown"
        )
        await state.clear()
        return
    
    # Config ga qo'shish (runtime uchun)
    from config import CASHIER_IDS
    if user_id not in CASHIER_IDS:
        CASHIER_IDS.append(user_id)
    
    await set_user_role(user_id, "cashier")
    
    await message.answer(
        f"✅ *{user['full_name']}* (`{user_id}`) kassir sifatida qo'shildi!\n\n"
        f"⚠️ *Muhim:* `config.py` faylida `CASHIER_IDS` ga `{user_id}` ni qo'shing, "
        f"chunki bot qayta ishga tushganda bu o'zgarish saqlanmaydi.",
        parse_mode="Markdown"
    )
    await state.clear()


# ===================== CASHIERS LIST =====================

@router.message(F.text == "💼 Kassirlar ro'yxati")
async def cashiers_list(message: Message, state: FSMContext):
    if not is_admin(message.from_user.id):
        return
    
    from config import CASHIER_IDS
    
    if not CASHIER_IDS:
        await message.answer("📭 Kassirlar ro'yxati bo'sh.\n\n'➕ Kassir qo'shish' tugmasini bosing.")
        return
    
    text = "💼 *Kassirlar ro'yxati:*\n\n"
    for i, cashier_id in enumerate(CASHIER_IDS, 1):
        user = await get_user(cashier_id)
        if user:
            text += f"{i}. {user['full_name']} — `{cashier_id}`\n"
        else:
            text += f"{i}. ID: `{cashier_id}` (ma'lumot yo'q)\n"
    
    text += f"\n📝 Jami: {len(CASHIER_IDS)} ta kassir"
    await message.answer(text, parse_mode="Markdown")


# ===================== STATISTICS =====================

@router.message(F.text == "📊 Statistika")
async def admin_stats(message: Message, state: FSMContext):
    if not is_admin(message.from_user.id):
        return
    
    from database.db import get_daily_stats
    from datetime import datetime
    
    today = datetime.now().strftime("%Y-%m-%d")
    stats = await get_daily_stats(today)
    
    total = stats["total_amount"] or 0
    total_orders = stats["total_orders"] or 0
    confirmed = stats["confirmed_orders"] or 0
    rejected = stats["rejected_orders"] or 0
    pending = stats["pending_orders"] or 0
    
    text = (
        f"📊 *Admin Statistikasi*\n"
        f"📅 Sana: {datetime.now().strftime('%d.%m.%Y')}\n\n"
        f"📦 Jami buyurtmalar: *{total_orders}* ta\n"
        f"✅ Tasdiqlangan: *{confirmed}* ta\n"
        f"❌ Rad etilgan: *{rejected}* ta\n"
        f"⏳ Kutilmoqda: *{pending}* ta\n\n"
        f"💰 Kunlik daromad: *{total:,.0f} so'm*\n\n"
        f"💵 Naqd: {stats['cash_amount'] or 0:,.0f} so'm\n"
        f"💳 Karta: {stats['card_amount'] or 0:,.0f} so'm\n"
        f"📱 Click: {stats['click_amount'] or 0:,.0f} so'm\n"
        f"📲 Payme: {stats['payme_amount'] or 0:,.0f} so'm\n"
        f"🏦 Bank: {stats['transfer_amount'] or 0:,.0f} so'm"
    )
    
    await message.answer(text, parse_mode="Markdown")


# ===================== USERS LIST =====================

@router.message(F.text == "👥 Foydalanuvchilar")
async def users_list(message: Message, state: FSMContext):
    if not is_admin(message.from_user.id):
        return
    
    import aiosqlite
    
    async with aiosqlite.connect("bookstore.db") as db:
        db.row_factory = aiosqlite.Row
        async with db.execute(
            "SELECT * FROM users ORDER BY created_at DESC LIMIT 20"
        ) as cursor:
            users = await cursor.fetchall()
    
    if not users:
        await message.answer("📭 Foydalanuvchilar yo'q.")
        return
    
    text = f"👥 *So'nggi {len(users)} foydalanuvchi:*\n\n"
    for i, user in enumerate(users, 1):
        role_icon = "👑" if user["role"] == "admin" else "💼" if user["role"] == "cashier" else "👤"
        text += (
            f"{i}. {role_icon} {user['full_name']}\n"
            f"   📱 {user['phone'] or '—'}\n"
            f"   🆔 `{user['user_id']}`\n\n"
        )
    
    await message.answer(text, parse_mode="Markdown")
