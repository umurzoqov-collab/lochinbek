"""
⚙️ Konfiguratsiya fayli
"""

import os

# 🔑 BOT TOKEN - @BotFather dan oling
BOT_TOKEN = "8837927389:AAH216TMubcwXqxK-BgjhYBQms86JTG1Bo8"

# 👑 ADMIN va KASSIR ID lari (Telegram user ID)
# ID ni bilish uchun @userinfobot ga /start yozing
ADMIN_IDS = [
    6649526083,  # Bosh admin ID ni shu yerga yozing
]

CASHIER_IDS = [
    8257648087,  # Kassir ID ni shu yerga yozing
]

# 📊 Buyurtma holatlari
class OrderStatus:
    PENDING = "pending"        # Kutilmoqda
    CONFIRMED = "confirmed"    # Tasdiqlangan
    PAID = "paid"             # To'langan
    REJECTED = "rejected"     # Rad etilgan
    CANCELLED = "cancelled"   # Bekor qilingan

# 💳 To'lov usullari
class PaymentMethod:
    CASH = "cash"
    CARD = "card"
    CLICK = "click"
    PAYME = "payme"
    TRANSFER = "transfer"

PAYMENT_LABELS = {
    "uz": {
        PaymentMethod.CASH: "💵 Naqd pul",
        PaymentMethod.CARD: "💳 Karta (terminal)",
        PaymentMethod.CLICK: "📱 Click",
        PaymentMethod.PAYME: "📲 Payme",
        PaymentMethod.TRANSFER: "🏦 Bank o'tkazmasi",
    },
    "ru": {
        PaymentMethod.CASH: "💵 Наличные",
        PaymentMethod.CARD: "💳 Карта (терминал)",
        PaymentMethod.CLICK: "📱 Click",
        PaymentMethod.PAYME: "📲 Payme",
        PaymentMethod.TRANSFER: "🏦 Банковский перевод",
    },
    "en": {
        PaymentMethod.CASH: "💵 Cash",
        PaymentMethod.CARD: "💳 Card (terminal)",
        PaymentMethod.CLICK: "📱 Click",
        PaymentMethod.PAYME: "📲 Payme",
        PaymentMethod.TRANSFER: "🏦 Bank transfer",
    }
}

# 📚 Kitob kategoriyalari
BOOK_CATEGORIES = [
    "📖 Badiiy adabiyot",
    "🔬 Fan va texnologiya", 
    "💼 Biznes va iqtisod",
    "👶 Bolalar uchun",
    "📚 Darsliklar",
    "🧠 Psixologiya",
    "🌍 Tarix va geografiya",
    "🎨 San'at va madaniyat",
    "🗣️ Til o'rganish",
    "📰 Boshqa",
]

# 💰 Valyuta
CURRENCY = "so'm"

# ⏰ Buyurtma muddati (daqiqada)
ORDER_TIMEOUT_MINUTES = 30
