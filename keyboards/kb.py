"""
⌨️ Klaviaturalar moduli
"""

from aiogram.types import (
    ReplyKeyboardMarkup, KeyboardButton,
    InlineKeyboardMarkup, InlineKeyboardButton
)
from aiogram.utils.keyboard import ReplyKeyboardBuilder, InlineKeyboardBuilder

from locales.texts import t
from config import PAYMENT_LABELS, PaymentMethod


def lang_keyboard() -> InlineKeyboardMarkup:
    """Til tanlash klaviaturasi"""
    builder = InlineKeyboardBuilder()
    builder.button(text="🇺🇿 O'zbek", callback_data="lang_uz")
    builder.button(text="🇷🇺 Русский", callback_data="lang_ru")
    builder.button(text="🇬🇧 English", callback_data="lang_en")
    builder.adjust(3)
    return builder.as_markup()


def contact_keyboard(lang: str) -> ReplyKeyboardMarkup:
    """Kontakt yuborish klaviaturasi"""
    builder = ReplyKeyboardBuilder()
    builder.button(
        text=t("share_contact", lang),
        request_contact=True
    )
    return builder.as_markup(resize_keyboard=True, one_time_keyboard=True)


def main_menu_keyboard(lang: str, is_cashier: bool = False, is_admin: bool = False) -> ReplyKeyboardMarkup:
    """Asosiy menyu klaviaturasi"""
    builder = ReplyKeyboardBuilder()
    builder.button(text=t("btn_new_order", lang))
    builder.button(text=t("btn_my_orders", lang))
    if is_cashier or is_admin:
        builder.button(text="💼 Kassir Paneli")
    if is_admin:
        builder.button(text="👑 Admin Paneli")
    builder.button(text=t("btn_help", lang))
    builder.button(text=t("btn_change_lang", lang))
    builder.adjust(2)
    return builder.as_markup(resize_keyboard=True)


def payment_keyboard(lang: str) -> InlineKeyboardMarkup:
    """To'lov usullari klaviaturasi"""
    builder = InlineKeyboardBuilder()
    payments = PAYMENT_LABELS.get(lang, PAYMENT_LABELS["uz"])
    for method, label in payments.items():
        builder.button(text=label, callback_data=f"pay_{method}")
    builder.button(text=t("btn_cancel", lang), callback_data="cancel_order")
    builder.adjust(2, 2, 1)
    return builder.as_markup()


def order_confirm_keyboard(lang: str) -> InlineKeyboardMarkup:
    """Buyurtmani tasdiqlash klaviaturasi"""
    builder = InlineKeyboardBuilder()
    builder.button(text=t("btn_confirm", lang), callback_data="confirm_order")
    builder.button(text=t("btn_edit", lang), callback_data="edit_order")
    builder.button(text=t("btn_cancel", lang), callback_data="cancel_order")
    builder.adjust(2, 1)
    return builder.as_markup()


def cashier_menu_keyboard() -> ReplyKeyboardMarkup:
    """Kassir menyu klaviaturasi"""
    builder = ReplyKeyboardBuilder()
    builder.button(text="📋 Kutilayotgan buyurtmalar")
    builder.button(text="📊 Kunlik hisobot")
    builder.button(text="📅 Bugungi barcha buyurtmalar")
    builder.button(text="🏠 Asosiy Menyu")
    builder.adjust(2, 1, 1)
    return builder.as_markup(resize_keyboard=True)


def cashier_order_keyboard(order_id: int) -> InlineKeyboardMarkup:
    """Kassir uchun buyurtma boshqaruv klaviaturasi"""
    builder = InlineKeyboardBuilder()
    builder.button(text="✅ Tasdiqlash", callback_data=f"cashier_confirm_{order_id}")
    builder.button(text="❌ Rad etish", callback_data=f"cashier_reject_{order_id}")
    builder.adjust(2)
    return builder.as_markup()


def admin_menu_keyboard() -> ReplyKeyboardMarkup:
    """Admin menyu klaviaturasi"""
    builder = ReplyKeyboardBuilder()
    builder.button(text="👥 Foydalanuvchilar")
    builder.button(text="📊 Statistika")
    builder.button(text="💼 Kassirlar ro'yxati")
    builder.button(text="➕ Kassir qo'shish")
    builder.button(text="🏠 Asosiy Menyu")
    builder.adjust(2, 2, 1)
    return builder.as_markup(resize_keyboard=True)


def back_keyboard(lang: str) -> ReplyKeyboardMarkup:
    """Orqaga qaytish klaviaturasi"""
    builder = ReplyKeyboardBuilder()
    builder.button(text=t("btn_main_menu", lang))
    return builder.as_markup(resize_keyboard=True)
