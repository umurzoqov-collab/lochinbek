"""
👤 Mijoz handlerlari
"""

import logging
from datetime import datetime
from aiogram import Router, F, Bot
from aiogram.types import Message, CallbackQuery
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.filters import CommandStart, Command

from config import CASHIER_IDS, ADMIN_IDS, PAYMENT_LABELS, PaymentMethod
from database.db import (
    create_or_update_user, get_user, update_user_language,
    update_user_phone, create_order, get_customer_orders, get_order
)
from keyboards.kb import (
    lang_keyboard, contact_keyboard, main_menu_keyboard,
    payment_keyboard, order_confirm_keyboard, back_keyboard
)
from locales.texts import t

router = Router()
logger = logging.getLogger(__name__)


class OrderState(StatesGroup):
    waiting_for_items = State()
    waiting_for_payment = State()
    waiting_for_confirmation = State()


class RegistrationState(StatesGroup):
    waiting_for_lang = State()
    waiting_for_phone = State()


def get_lang(user_data) -> str:
    if user_data:
        return user_data["language"]
    return "uz"


def is_cashier(user_id: int) -> bool:
    return user_id in CASHIER_IDS or user_id in ADMIN_IDS


def is_admin(user_id: int) -> bool:
    return user_id in ADMIN_IDS


def format_payment(method: str, lang: str) -> str:
    return PAYMENT_LABELS.get(lang, PAYMENT_LABELS["uz"]).get(method, method)


def format_order_status(status: str, lang: str) -> str:
    status_map = {
        "pending": t("status_pending", lang),
        "confirmed": t("status_confirmed", lang),
        "paid": t("status_paid", lang),
        "rejected": t("status_rejected", lang),
        "cancelled": t("status_cancelled", lang),
    }
    return status_map.get(status, status)


# ===================== START =====================

@router.message(CommandStart())
async def cmd_start(message: Message, state: FSMContext):
    await state.clear()
    user = await get_user(message.from_user.id)
    
    await create_or_update_user(
        message.from_user.id,
        message.from_user.username or "",
        message.from_user.full_name,
    )
    
    if user and user["phone"]:
        lang = user["language"]
        cashier = is_cashier(message.from_user.id)
        admin = is_admin(message.from_user.id)
        await message.answer(
            t("main_menu", lang),
            reply_markup=main_menu_keyboard(lang, cashier, admin),
            parse_mode="Markdown"
        )
    else:
        await message.answer(
            t("welcome", "uz"),
            reply_markup=lang_keyboard(),
            parse_mode="Markdown"
        )
        await state.set_state(RegistrationState.waiting_for_lang)


@router.callback_query(F.data.startswith("lang_"), RegistrationState.waiting_for_lang)
async def process_lang_selection(callback: CallbackQuery, state: FSMContext):
    lang = callback.data.replace("lang_", "")
    await update_user_language(callback.from_user.id, lang)
    await state.update_data(lang=lang)
    
    await callback.message.edit_text(
        t("lang_selected", lang),
        parse_mode="Markdown"
    )
    await callback.message.answer(
        "👇",
        reply_markup=contact_keyboard(lang)
    )
    await state.set_state(RegistrationState.waiting_for_phone)
    await callback.answer()


@router.message(RegistrationState.waiting_for_phone, F.contact)
async def process_phone(message: Message, state: FSMContext):
    data = await state.get_data()
    lang = data.get("lang", "uz")
    
    phone = message.contact.phone_number
    await update_user_phone(message.from_user.id, phone)
    
    cashier = is_cashier(message.from_user.id)
    admin = is_admin(message.from_user.id)
    
    await state.clear()
    await message.answer(
        t("phone_saved", lang),
        reply_markup=main_menu_keyboard(lang, cashier, admin),
        parse_mode="Markdown"
    )


# ===================== LANGUAGE CHANGE =====================

@router.message(F.text.in_(["🌐 Tilni O'zgartirish", "🌐 Изменить язык", "🌐 Change Language"]))
@router.message(Command("lang"))
async def change_language(message: Message, state: FSMContext):
    await state.clear()
    await message.answer(
        t("welcome", "uz"),
        reply_markup=lang_keyboard(),
        parse_mode="Markdown"
    )
    await state.set_state(RegistrationState.waiting_for_lang)


@router.callback_query(F.data.startswith("lang_"), RegistrationState.waiting_for_lang)
async def change_lang_callback(callback: CallbackQuery, state: FSMContext):
    lang = callback.data.replace("lang_", "")
    await update_user_language(callback.from_user.id, lang)
    
    cashier = is_cashier(callback.from_user.id)
    admin = is_admin(callback.from_user.id)
    
    await state.clear()
    await callback.message.edit_reply_markup()
    await callback.message.answer(
        t("main_menu", lang),
        reply_markup=main_menu_keyboard(lang, cashier, admin),
        parse_mode="Markdown"
    )
    await callback.answer()


# ===================== MAIN MENU =====================

@router.message(F.text.in_(["🏠 Asosiy Menyu", "🏠 Главное Меню", "🏠 Main Menu"]))
async def main_menu(message: Message, state: FSMContext):
    await state.clear()
    user = await get_user(message.from_user.id)
    lang = get_lang(user)
    cashier = is_cashier(message.from_user.id)
    admin = is_admin(message.from_user.id)
    await message.answer(
        t("main_menu", lang),
        reply_markup=main_menu_keyboard(lang, cashier, admin),
        parse_mode="Markdown"
    )


# ===================== NEW ORDER =====================

@router.message(F.text.in_(["📋 Yangi Buyurtma", "📋 Новый Заказ", "📋 New Order"]))
@router.message(Command("new_order"))
async def new_order(message: Message, state: FSMContext):
    await state.clear()
    user = await get_user(message.from_user.id)
    lang = get_lang(user)
    
    if not user or not user["phone"]:
        await message.answer(t("welcome", lang), reply_markup=lang_keyboard(), parse_mode="Markdown")
        await state.set_state(RegistrationState.waiting_for_lang)
        return
    
    await message.answer(
        t("enter_items", lang),
        reply_markup=back_keyboard(lang),
        parse_mode="Markdown"
    )
    await state.set_state(OrderState.waiting_for_items)
    await state.update_data(lang=lang)


@router.message(OrderState.waiting_for_items)
async def process_items(message: Message, state: FSMContext):
    if message.text in ["🏠 Asosiy Menyu", "🏠 Главное Меню", "🏠 Main Menu"]:
        await main_menu(message, state)
        return
    
    data = await state.get_data()
    lang = data.get("lang", "uz")
    
    items = message.text.strip()
    await state.update_data(items=items)
    
    await message.answer(
        t("choose_payment", lang),
        reply_markup=payment_keyboard(lang),
        parse_mode="Markdown"
    )
    await state.set_state(OrderState.waiting_for_payment)


@router.callback_query(F.data.startswith("pay_"), OrderState.waiting_for_payment)
async def process_payment(callback: CallbackQuery, state: FSMContext):
    payment_method = callback.data.replace("pay_", "")
    data = await state.get_data()
    lang = data.get("lang", "uz")
    items = data.get("items", "")
    
    await state.update_data(payment=payment_method)
    
    payment_label = format_payment(payment_method, lang)
    
    preview = t("order_preview", lang,
                items=items,
                payment=payment_label)
    
    await callback.message.edit_text(
        preview,
        reply_markup=order_confirm_keyboard(lang),
        parse_mode="Markdown"
    )
    await state.set_state(OrderState.waiting_for_confirmation)
    await callback.answer()


@router.callback_query(F.data == "cancel_order")
async def cancel_order(callback: CallbackQuery, state: FSMContext):
    data = await state.get_data()
    lang = data.get("lang", "uz")
    await state.clear()
    
    user = await get_user(callback.from_user.id)
    cashier = is_cashier(callback.from_user.id)
    admin = is_admin(callback.from_user.id)
    
    await callback.message.edit_text(t("order_cancelled", lang))
    await callback.message.answer(
        t("main_menu", lang),
        reply_markup=main_menu_keyboard(lang, cashier, admin),
        parse_mode="Markdown"
    )
    await callback.answer()


@router.callback_query(F.data == "edit_order", OrderState.waiting_for_confirmation)
async def edit_order(callback: CallbackQuery, state: FSMContext):
    data = await state.get_data()
    lang = data.get("lang", "uz")
    
    await callback.message.edit_text(
        t("enter_items", lang),
        parse_mode="Markdown"
    )
    await state.set_state(OrderState.waiting_for_items)
    await callback.answer()


@router.callback_query(F.data == "confirm_order", OrderState.waiting_for_confirmation)
async def confirm_order(callback: CallbackQuery, state: FSMContext, bot: Bot):
    data = await state.get_data()
    lang = data.get("lang", "uz")
    items = data.get("items", "")
    payment = data.get("payment", PaymentMethod.CASH)
    
    user = await get_user(callback.from_user.id)
    
    order_id = await create_order(
        customer_id=callback.from_user.id,
        customer_name=user["full_name"] if user else callback.from_user.full_name,
        customer_phone=user["phone"] if user else "—",
        items=items,
        payment_method=payment
    )
    
    order = await get_order(order_id)
    payment_label = format_payment(payment, lang)
    
    await state.clear()
    
    cashier_kb = is_cashier(callback.from_user.id)
    admin = is_admin(callback.from_user.id)
    
    await callback.message.edit_text(
        t("order_sent", lang, order_number=order["order_number"]),
        parse_mode="Markdown"
    )
    await callback.message.answer(
        t("main_menu", lang),
        reply_markup=main_menu_keyboard(lang, cashier_kb, admin),
        parse_mode="Markdown"
    )
    
    # Kassirga xabar yuborish
    from keyboards.kb import cashier_order_keyboard
    from locales.texts import t as txt
    
    cashier_msg = txt("cashier_order_card", "uz",
        order_number=order["order_number"],
        name=order["customer_name"],
        phone=order["customer_phone"],
        items=items,
        payment=format_payment(payment, "uz"),
        time=datetime.now().strftime("%H:%M:%S")
    )
    
    for cashier_id in CASHIER_IDS:
        try:
            await bot.send_message(
                cashier_id,
                cashier_msg,
                reply_markup=cashier_order_keyboard(order_id),
                parse_mode="Markdown"
            )
        except Exception as e:
            logger.error(f"Kassirga xabar yuborishda xato: {e}")
    
    await callback.answer("✅")


# ===================== MY ORDERS =====================

@router.message(F.text.in_(["📦 Mening Buyurtmalarim", "📦 Мои Заказы", "📦 My Orders"]))
@router.message(Command("my_orders"))
async def my_orders(message: Message, state: FSMContext):
    await state.clear()
    user = await get_user(message.from_user.id)
    lang = get_lang(user)
    
    orders = await get_customer_orders(message.from_user.id)
    
    if not orders:
        await message.answer(t("no_orders", lang), parse_mode="Markdown")
        return
    
    text = t("my_orders_header", lang)
    for order in orders:
        status = format_order_status(order["status"], lang)
        payment = format_payment(order["payment_method"], lang)
        amount = f"{order['total_amount']:,.0f}" if order["total_amount"] else "—"
        
        text += (
            f"🔢 `{order['order_number']}`\n"
            f"📋 {order['items'][:50]}{'...' if len(order['items']) > 50 else ''}\n"
            f"💳 {payment}\n"
            f"💰 {amount} so'm\n"
            f"📊 {status}\n"
            f"🕐 {order['created_at'][:16]}\n"
            f"{'─' * 20}\n"
        )
    
    cashier = is_cashier(message.from_user.id)
    admin = is_admin(message.from_user.id)
    await message.answer(text, parse_mode="Markdown")


# ===================== HELP =====================

@router.message(F.text.in_(["❓ Yordam", "❓ Помощь", "❓ Help"]))
@router.message(Command("help"))
async def help_cmd(message: Message, state: FSMContext):
    user = await get_user(message.from_user.id)
    lang = get_lang(user)
    await message.answer(t("help_text", lang), parse_mode="Markdown")
