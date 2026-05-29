"""
💼 Kassir handlerlari
"""

import logging
from datetime import datetime
from aiogram import Router, F, Bot
from aiogram.types import Message, CallbackQuery
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.filters import Command

from config import CASHIER_IDS, ADMIN_IDS, PAYMENT_LABELS
from database.db import (
    get_pending_orders, get_order, update_order_status,
    update_order_amount, get_daily_stats, get_all_orders_today, get_user
)
from keyboards.kb import cashier_menu_keyboard, cashier_order_keyboard
from locales.texts import t

router = Router()
logger = logging.getLogger(__name__)


class CashierState(StatesGroup):
    waiting_for_amount = State()
    waiting_for_reject_reason = State()


def is_cashier(user_id: int) -> bool:
    return user_id in CASHIER_IDS or user_id in ADMIN_IDS


def format_payment(method: str, lang: str = "uz") -> str:
    return PAYMENT_LABELS.get(lang, PAYMENT_LABELS["uz"]).get(method, method)


def format_order_status(status: str) -> str:
    status_map = {
        "pending": "⏳ Kutilmoqda",
        "confirmed": "✅ Tasdiqlangan",
        "paid": "💰 To'langan",
        "rejected": "❌ Rad etilgan",
        "cancelled": "🚫 Bekor qilingan",
    }
    return status_map.get(status, status)


# ===================== CASHIER PANEL =====================

@router.message(F.text == "💼 Kassir Paneli")
@router.message(Command("cashier"))
async def cashier_panel(message: Message, state: FSMContext):
    await state.clear()
    if not is_cashier(message.from_user.id):
        await message.answer("🚫 Sizda kassir huquqi yo'q.")
        return
    
    await message.answer(
        "💼 *Kassir Paneli*\n\nXizmatni tanlang:",
        reply_markup=cashier_menu_keyboard(),
        parse_mode="Markdown"
    )


# ===================== PENDING ORDERS =====================

@router.message(F.text == "📋 Kutilayotgan buyurtmalar")
async def show_pending_orders(message: Message, state: FSMContext):
    if not is_cashier(message.from_user.id):
        return
    
    orders = await get_pending_orders()
    
    if not orders:
        await message.answer("✅ Hozircha kutilayotgan buyurtmalar yo'q.")
        return
    
    await message.answer(f"📋 *Kutilayotgan buyurtmalar: {len(orders)} ta*", parse_mode="Markdown")
    
    for order in orders:
        payment = format_payment(order["payment_method"])
        text = (
            f"🆕 *Yangi Buyurtma*\n\n"
            f"🔢 №: `{order['order_number']}`\n"
            f"👤 Mijoz: {order['customer_name']}\n"
            f"📞 Tel: {order['customer_phone']}\n"
            f"📋 *Kitoblar:*\n{order['items']}\n\n"
            f"💳 To'lov: {payment}\n"
            f"🕐 Vaqt: {order['created_at'][11:16]}"
        )
        await message.answer(
            text,
            reply_markup=cashier_order_keyboard(order["id"]),
            parse_mode="Markdown"
        )


# ===================== CASHIER CONFIRM =====================

@router.callback_query(F.data.startswith("cashier_confirm_"))
async def cashier_confirm_order(callback: CallbackQuery, state: FSMContext):
    if not is_cashier(callback.from_user.id):
        await callback.answer("🚫 Ruxsat yo'q", show_alert=True)
        return
    
    order_id = int(callback.data.replace("cashier_confirm_", ""))
    order = await get_order(order_id)
    
    if not order:
        await callback.answer("❌ Buyurtma topilmadi", show_alert=True)
        return
    
    if order["status"] != "pending":
        await callback.answer(
            f"⚠️ Buyurtma allaqachon {format_order_status(order['status'])} holatida!",
            show_alert=True
        )
        return
    
    await state.update_data(confirming_order_id=order_id, order_number=order["order_number"])
    await state.set_state(CashierState.waiting_for_amount)
    
    await callback.message.edit_reply_markup()
    await callback.message.answer(
        f"💰 Buyurtma №`{order['order_number']}` uchun umumiy summani kiriting (so'mda):\n"
        f"_(Masalan: 85000)_",
        parse_mode="Markdown"
    )
    await callback.answer()


@router.message(CashierState.waiting_for_amount)
async def process_amount(message: Message, state: FSMContext, bot: Bot):
    data = await state.get_data()
    order_id = data.get("confirming_order_id")
    
    try:
        amount_text = message.text.replace(" ", "").replace(",", "").replace(".", "")
        amount = float(amount_text)
    except ValueError:
        await message.answer("❌ Noto'g'ri summa. Iltimos, faqat raqam kiriting.\n_(Masalan: 85000)_", parse_mode="Markdown")
        return
    
    await update_order_amount(order_id, amount)
    await update_order_status(order_id, "confirmed", message.from_user.id)
    
    order = await get_order(order_id)
    payment = format_payment(order["payment_method"])
    
    await state.clear()
    
    await message.answer(
        f"✅ *Buyurtma tasdiqlandi!*\n\n"
        f"🔢 №: `{order['order_number']}`\n"
        f"👤 Mijoz: {order['customer_name']}\n"
        f"💰 Summa: *{amount:,.0f} so'm*\n"
        f"💳 To'lov: {payment}",
        parse_mode="Markdown"
    )
    
    # Mijozga xabar
    try:
        user = await get_user(order["customer_id"])
        lang = user["language"] if user else "uz"
        
        customer_payment = format_payment(order["payment_method"], lang)
        customer_msg = t("order_confirmed_customer", lang,
            order_number=order["order_number"],
            amount=f"{amount:,.0f}",
            payment=customer_payment
        )
        await bot.send_message(order["customer_id"], customer_msg, parse_mode="Markdown")
    except Exception as e:
        logger.error(f"Mijozga xabar yuborishda xato: {e}")


# ===================== CASHIER REJECT =====================

@router.callback_query(F.data.startswith("cashier_reject_"))
async def cashier_reject_order(callback: CallbackQuery, state: FSMContext):
    if not is_cashier(callback.from_user.id):
        await callback.answer("🚫 Ruxsat yo'q", show_alert=True)
        return
    
    order_id = int(callback.data.replace("cashier_reject_", ""))
    order = await get_order(order_id)
    
    if not order:
        await callback.answer("❌ Buyurtma topilmadi", show_alert=True)
        return
    
    if order["status"] != "pending":
        await callback.answer(
            f"⚠️ Buyurtma allaqachon {format_order_status(order['status'])} holatida!",
            show_alert=True
        )
        return
    
    await state.update_data(rejecting_order_id=order_id, order_number=order["order_number"])
    await state.set_state(CashierState.waiting_for_reject_reason)
    
    await callback.message.edit_reply_markup()
    await callback.message.answer(
        f"📝 Buyurtma №`{order['order_number']}` uchun rad etish sababini kiriting:",
        parse_mode="Markdown"
    )
    await callback.answer()


@router.message(CashierState.waiting_for_reject_reason)
async def process_reject_reason(message: Message, state: FSMContext, bot: Bot):
    data = await state.get_data()
    order_id = data.get("rejecting_order_id")
    reason = message.text.strip()
    
    await update_order_status(order_id, "rejected", message.from_user.id, reason)
    
    order = await get_order(order_id)
    await state.clear()
    
    await message.answer(
        f"❌ *Buyurtma rad etildi*\n\n"
        f"🔢 №: `{order['order_number']}`\n"
        f"📝 Sabab: {reason}",
        parse_mode="Markdown"
    )
    
    # Mijozga xabar
    try:
        user = await get_user(order["customer_id"])
        lang = user["language"] if user else "uz"
        
        customer_msg = t("order_rejected_customer", lang,
            order_number=order["order_number"],
            reason=reason
        )
        await bot.send_message(order["customer_id"], customer_msg, parse_mode="Markdown")
    except Exception as e:
        logger.error(f"Mijozga xabar yuborishda xato: {e}")


# ===================== DAILY REPORT =====================

@router.message(F.text == "📊 Kunlik hisobot")
async def daily_report(message: Message, state: FSMContext):
    if not is_cashier(message.from_user.id):
        return
    
    today = datetime.now().strftime("%Y-%m-%d")
    stats = await get_daily_stats(today)
    
    total = stats["total_amount"] or 0
    cash = stats["cash_amount"] or 0
    card = stats["card_amount"] or 0
    click = stats["click_amount"] or 0
    payme = stats["payme_amount"] or 0
    transfer = stats["transfer_amount"] or 0
    
    confirmed = stats["confirmed_orders"] or 0
    rejected = stats["rejected_orders"] or 0
    pending = stats["pending_orders"] or 0
    total_orders = stats["total_orders"] or 0
    
    report = (
        f"📊 *Kunlik Hisobot — {datetime.now().strftime('%d.%m.%Y')}*\n\n"
        f"📦 *Buyurtmalar:*\n"
        f"• Jami: {total_orders} ta\n"
        f"• ✅ Tasdiqlangan: {confirmed} ta\n"
        f"• ❌ Rad etilgan: {rejected} ta\n"
        f"• ⏳ Kutilmoqda: {pending} ta\n\n"
        f"💰 *To'lovlar bo'yicha:*\n"
        f"• 💵 Naqd: {cash:,.0f} so'm\n"
        f"• 💳 Karta: {card:,.0f} so'm\n"
        f"• 📱 Click: {click:,.0f} so'm\n"
        f"• 📲 Payme: {payme:,.0f} so'm\n"
        f"• 🏦 Bank o'tkazmasi: {transfer:,.0f} so'm\n\n"
        f"💎 *JAMI DAROMAD: {total:,.0f} so'm*\n\n"
        f"🕐 Hisobot vaqti: {datetime.now().strftime('%H:%M')}"
    )
    
    await message.answer(report, parse_mode="Markdown")


# ===================== ALL TODAY ORDERS =====================

@router.message(F.text == "📅 Bugungi barcha buyurtmalar")
async def all_today_orders(message: Message, state: FSMContext):
    if not is_cashier(message.from_user.id):
        return
    
    orders = await get_all_orders_today()
    
    if not orders:
        await message.answer("📭 Bugun hali buyurtmalar yo'q.")
        return
    
    await message.answer(f"📅 *Bugungi buyurtmalar: {len(orders)} ta*", parse_mode="Markdown")
    
    text = ""
    for i, order in enumerate(orders, 1):
        status = format_order_status(order["status"])
        payment = format_payment(order["payment_method"])
        amount = f"{order['total_amount']:,.0f}" if order["total_amount"] else "—"
        
        text += (
            f"{i}. `{order['order_number']}`\n"
            f"   👤 {order['customer_name']}\n"
            f"   💳 {payment} | 💰 {amount} so'm\n"
            f"   📊 {status}\n"
            f"   🕐 {order['created_at'][11:16]}\n\n"
        )
        
        # Har 10 ta buyurtmadan keyin yangi xabar
        if i % 10 == 0:
            await message.answer(text, parse_mode="Markdown")
            text = ""
    
    if text:
        await message.answer(text, parse_mode="Markdown")
