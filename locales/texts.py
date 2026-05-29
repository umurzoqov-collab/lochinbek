"""
🌐 Ko'p tilli tarjimalar
Uzbek / Russian / English
"""

TEXTS = {
    # ===================== START =====================
    "welcome": {
        "uz": "📚 *Kitob Do'koniga Xush Kelibsiz!*\n\nIltimos, tilni tanlang:",
        "ru": "📚 *Добро пожаловать в Книжный Магазин!*\n\nПожалуйста, выберите язык:",
        "en": "📚 *Welcome to Book Store!*\n\nPlease select a language:",
    },
    "lang_selected": {
        "uz": "✅ O'zbek tili tanlandi!\n\n📞 Iltimos, telefon raqamingizni yuboring:",
        "ru": "✅ Выбран русский язык!\n\n📞 Пожалуйста, отправьте ваш номер телефона:",
        "en": "✅ English selected!\n\n📞 Please share your phone number:",
    },
    "share_contact": {
        "uz": "📞 Telefon raqamingizni ulashing",
        "ru": "📞 Поделиться номером телефона",
        "en": "📞 Share phone number",
    },
    "phone_saved": {
        "uz": "✅ Ma'lumotlaringiz saqlandi!\n\n🏠 *Asosiy Menyu*\n\nNima qilishni xohlaysiz?",
        "ru": "✅ Данные сохранены!\n\n🏠 *Главное Меню*\n\nЧто вы хотите сделать?",
        "en": "✅ Info saved!\n\n🏠 *Main Menu*\n\nWhat would you like to do?",
    },
    
    # ===================== MAIN MENU =====================
    "main_menu": {
        "uz": "🏠 *Asosiy Menyu*\n\nXizmatni tanlang:",
        "ru": "🏠 *Главное Меню*\n\nВыберите услугу:",
        "en": "🏠 *Main Menu*\n\nSelect a service:",
    },
    "btn_new_order": {
        "uz": "📋 Yangi Buyurtma",
        "ru": "📋 Новый Заказ",
        "en": "📋 New Order",
    },
    "btn_my_orders": {
        "uz": "📦 Mening Buyurtmalarim",
        "ru": "📦 Мои Заказы",
        "en": "📦 My Orders",
    },
    "btn_help": {
        "uz": "❓ Yordam",
        "ru": "❓ Помощь",
        "en": "❓ Help",
    },
    "btn_change_lang": {
        "uz": "🌐 Tilni O'zgartirish",
        "ru": "🌐 Изменить язык",
        "en": "🌐 Change Language",
    },

    # ===================== ORDER FLOW =====================
    "enter_items": {
        "uz": (
            "📋 *Yangi Buyurtma*\n\n"
            "Olmoqchi bo'lgan kitoblaringizni yozing.\n\n"
            "📝 *Namuna:*\n"
            "• Nutq san'ati - Oybek Nematov - 1 dona\n"
            "• Python dasturlash - 2 dona\n"
            "• Alisher Navoiy asarlari - 3 dona\n\n"
            "💡 Kitob nomi, muallif va soni yozing:"
        ),
        "ru": (
            "📋 *Новый Заказ*\n\n"
            "Напишите книги, которые хотите купить.\n\n"
            "📝 *Пример:*\n"
            "• Война и мир - Толстой - 1 шт\n"
            "• Python программирование - 2 шт\n\n"
            "💡 Напишите название, автора и количество:"
        ),
        "en": (
            "📋 *New Order*\n\n"
            "Write the books you want to buy.\n\n"
            "📝 *Example:*\n"
            "• Python Programming - Guido - 1 pc\n"
            "• Clean Code - Robert Martin - 2 pcs\n\n"
            "💡 Write book name, author and quantity:"
        ),
    },
    "choose_payment": {
        "uz": "💳 *To'lov usulini tanlang:*",
        "ru": "💳 *Выберите способ оплаты:*",
        "en": "💳 *Choose payment method:*",
    },
    "order_preview": {
        "uz": "📋 *Buyurtmangizni tekshiring:*\n\n{items}\n\n💳 To'lov: {payment}\n\n✅ Tasdiqlaysizmi?",
        "ru": "📋 *Проверьте ваш заказ:*\n\n{items}\n\n💳 Оплата: {payment}\n\n✅ Подтвердить?",
        "en": "📋 *Review your order:*\n\n{items}\n\n💳 Payment: {payment}\n\n✅ Confirm?",
    },
    "btn_confirm": {
        "uz": "✅ Tasdiqlash",
        "ru": "✅ Подтвердить",
        "en": "✅ Confirm",
    },
    "btn_cancel": {
        "uz": "❌ Bekor qilish",
        "ru": "❌ Отмена",
        "en": "❌ Cancel",
    },
    "btn_edit": {
        "uz": "✏️ O'zgartirish",
        "ru": "✏️ Изменить",
        "en": "✏️ Edit",
    },
    "order_sent": {
        "uz": (
            "✅ *Buyurtmangiz qabul qilindi!*\n\n"
            "🔢 Buyurtma №: `{order_number}`\n"
            "⏳ Kassir tez orada tasdiqlaydi.\n\n"
            "📲 Tasdiq kelganda sizga xabar yuboriladi."
        ),
        "ru": (
            "✅ *Ваш заказ принят!*\n\n"
            "🔢 Заказ №: `{order_number}`\n"
            "⏳ Кассир скоро подтвердит.\n\n"
            "📲 Вы получите уведомление при подтверждении."
        ),
        "en": (
            "✅ *Your order is received!*\n\n"
            "🔢 Order #: `{order_number}`\n"
            "⏳ Cashier will confirm soon.\n\n"
            "📲 You'll be notified when confirmed."
        ),
    },
    "order_cancelled": {
        "uz": "❌ Buyurtma bekor qilindi.",
        "ru": "❌ Заказ отменён.",
        "en": "❌ Order cancelled.",
    },

    # ===================== ORDER STATUS MESSAGES =====================
    "order_confirmed_customer": {
        "uz": (
            "✅ *Buyurtmangiz tasdiqlandi!*\n\n"
            "🔢 Buyurtma №: `{order_number}`\n"
            "💰 Jami summa: *{amount} so'm*\n"
            "💳 To'lov usuli: {payment}\n\n"
            "📍 Kassaga kelib to'lovni amalga oshiring."
        ),
        "ru": (
            "✅ *Ваш заказ подтверждён!*\n\n"
            "🔢 Заказ №: `{order_number}`\n"
            "💰 Итого: *{amount} сум*\n"
            "💳 Способ оплаты: {payment}\n\n"
            "📍 Подойдите к кассе для оплаты."
        ),
        "en": (
            "✅ *Your order is confirmed!*\n\n"
            "🔢 Order #: `{order_number}`\n"
            "💰 Total: *{amount} sum*\n"
            "💳 Payment: {payment}\n\n"
            "📍 Come to the cashier to pay."
        ),
    },
    "order_rejected_customer": {
        "uz": (
            "❌ *Buyurtmangiz rad etildi*\n\n"
            "🔢 Buyurtma №: `{order_number}`\n"
            "📝 Sabab: {reason}\n\n"
            "🔄 Yangi buyurtma berishingiz mumkin."
        ),
        "ru": (
            "❌ *Ваш заказ отклонён*\n\n"
            "🔢 Заказ №: `{order_number}`\n"
            "📝 Причина: {reason}\n\n"
            "🔄 Вы можете оформить новый заказ."
        ),
        "en": (
            "❌ *Your order was rejected*\n\n"
            "🔢 Order #: `{order_number}`\n"
            "📝 Reason: {reason}\n\n"
            "🔄 You can place a new order."
        ),
    },

    # ===================== MY ORDERS =====================
    "no_orders": {
        "uz": "📭 Sizda hali buyurtmalar yo'q.\n\n📋 Yangi buyurtma berish uchun tugmani bosing.",
        "ru": "📭 У вас пока нет заказов.\n\n📋 Нажмите кнопку для нового заказа.",
        "en": "📭 You have no orders yet.\n\n📋 Press the button to place a new order.",
    },
    "my_orders_header": {
        "uz": "📦 *Mening so'nggi buyurtmalarim:*\n\n",
        "ru": "📦 *Мои последние заказы:*\n\n",
        "en": "📦 *My recent orders:*\n\n",
    },

    # ===================== STATUS LABELS =====================
    "status_pending": {
        "uz": "⏳ Kutilmoqda",
        "ru": "⏳ Ожидание",
        "en": "⏳ Pending",
    },
    "status_confirmed": {
        "uz": "✅ Tasdiqlangan",
        "ru": "✅ Подтверждён",
        "en": "✅ Confirmed",
    },
    "status_paid": {
        "uz": "💰 To'langan",
        "ru": "💰 Оплачен",
        "en": "💰 Paid",
    },
    "status_rejected": {
        "uz": "❌ Rad etilgan",
        "ru": "❌ Отклонён",
        "en": "❌ Rejected",
    },
    "status_cancelled": {
        "uz": "🚫 Bekor qilingan",
        "ru": "🚫 Отменён",
        "en": "🚫 Cancelled",
    },

    # ===================== CASHIER =====================
    "cashier_menu": {
        "uz": "💼 *Kassir Paneli*\n\nXizmatni tanlang:",
        "ru": "💼 *Панель Кассира*\n\nВыберите действие:",
        "en": "💼 *Cashier Panel*\n\nSelect action:",
    },
    "btn_pending_orders": {
        "uz": "📋 Kutilayotgan buyurtmalar",
        "ru": "📋 Ожидающие заказы",
        "en": "📋 Pending orders",
    },
    "btn_daily_report": {
        "uz": "📊 Kunlik hisobot",
        "ru": "📊 Дневной отчёт",
        "en": "📊 Daily report",
    },
    "btn_all_today": {
        "uz": "📅 Bugungi barcha buyurtmalar",
        "ru": "📅 Все заказы сегодня",
        "en": "📅 All today's orders",
    },
    "no_pending": {
        "uz": "✅ Hozircha kutilayotgan buyurtmalar yo'q.",
        "ru": "✅ Ожидающих заказов нет.",
        "en": "✅ No pending orders.",
    },
    "cashier_order_card": {
        "uz": (
            "🆕 *Yangi Buyurtma!*\n\n"
            "🔢 №: `{order_number}`\n"
            "👤 Mijoz: {name}\n"
            "📞 Tel: {phone}\n"
            "📋 *Kitoblar:*\n{items}\n"
            "💳 To'lov: {payment}\n"
            "🕐 Vaqt: {time}"
        ),
        "ru": (
            "🆕 *Новый Заказ!*\n\n"
            "🔢 №: `{order_number}`\n"
            "👤 Клиент: {name}\n"
            "📞 Тел: {phone}\n"
            "📋 *Книги:*\n{items}\n"
            "💳 Оплата: {payment}\n"
            "🕐 Время: {time}"
        ),
        "en": (
            "🆕 *New Order!*\n\n"
            "🔢 #: `{order_number}`\n"
            "👤 Customer: {name}\n"
            "📞 Tel: {phone}\n"
            "📋 *Books:*\n{items}\n"
            "💳 Payment: {payment}\n"
            "🕐 Time: {time}"
        ),
    },
    "enter_amount": {
        "uz": "💰 Buyurtma №{order_number} uchun umumiy summani kiriting (so'mda):",
        "ru": "💰 Введите общую сумму для заказа №{order_number} (в сумах):",
        "en": "💰 Enter total amount for order #{order_number} (in sum):",
    },
    "enter_reject_reason": {
        "uz": "📝 Rad etish sababini kiriting:",
        "ru": "📝 Введите причину отклонения:",
        "en": "📝 Enter rejection reason:",
    },
    "invalid_amount": {
        "uz": "❌ Noto'g'ri summa. Iltimos, raqam kiriting.",
        "ru": "❌ Неверная сумма. Пожалуйста, введите число.",
        "en": "❌ Invalid amount. Please enter a number.",
    },

    # ===================== HELP =====================
    "help_text": {
        "uz": (
            "❓ *Yordam*\n\n"
            "📋 *Buyurtma berish:*\n"
            "1. 'Yangi Buyurtma' tugmasini bosing\n"
            "2. Kitob nomlarini yozing\n"
            "3. To'lov usulini tanlang\n"
            "4. Tasdiqlang va kuting\n\n"
            "📦 *Buyurtma holatlari:*\n"
            "⏳ Kutilmoqda - kassir ko'rib chiqmoqda\n"
            "✅ Tasdiqlangan - kassaga boring\n"
            "💰 To'langan - jarayon tugadi\n"
            "❌ Rad etilgan - kassir izoh qoldirgan\n\n"
            "📞 *Muammo bo'lsa:* Do'kon raqamiga qo'ng'iroq qiling"
        ),
        "ru": (
            "❓ *Помощь*\n\n"
            "📋 *Как сделать заказ:*\n"
            "1. Нажмите 'Новый Заказ'\n"
            "2. Напишите названия книг\n"
            "3. Выберите способ оплаты\n"
            "4. Подтвердите и ждите\n\n"
            "📦 *Статусы заказа:*\n"
            "⏳ Ожидание - кассир рассматривает\n"
            "✅ Подтверждён - подойдите к кассе\n"
            "💰 Оплачен - процесс завершён\n"
            "❌ Отклонён - кассир оставил комментарий\n\n"
            "📞 *Проблемы:* Позвоните в магазин"
        ),
        "en": (
            "❓ *Help*\n\n"
            "📋 *How to order:*\n"
            "1. Press 'New Order'\n"
            "2. Write book names\n"
            "3. Choose payment method\n"
            "4. Confirm and wait\n\n"
            "📦 *Order statuses:*\n"
            "⏳ Pending - cashier reviewing\n"
            "✅ Confirmed - go to cashier\n"
            "💰 Paid - process complete\n"
            "❌ Rejected - cashier left a note\n\n"
            "📞 *Issues:* Call the store"
        ),
    },

    # ===================== ERRORS =====================
    "not_authorized": {
        "uz": "🚫 Sizda bu bo'limga kirish huquqi yo'q.",
        "ru": "🚫 У вас нет доступа к этому разделу.",
        "en": "🚫 You don't have access to this section.",
    },
    "error_occurred": {
        "uz": "⚠️ Xatolik yuz berdi. Iltimos, qayta urinib ko'ring.",
        "ru": "⚠️ Произошла ошибка. Пожалуйста, попробуйте снова.",
        "en": "⚠️ An error occurred. Please try again.",
    },
    "btn_back": {
        "uz": "◀️ Orqaga",
        "ru": "◀️ Назад",
        "en": "◀️ Back",
    },
    "btn_main_menu": {
        "uz": "🏠 Asosiy Menyu",
        "ru": "🏠 Главное Меню",
        "en": "🏠 Main Menu",
    },
}


def t(key: str, lang: str = "uz", **kwargs) -> str:
    """Tarjimani olish"""
    text_dict = TEXTS.get(key, {})
    text = text_dict.get(lang, text_dict.get("uz", f"[{key}]"))
    if kwargs:
        try:
            text = text.format(**kwargs)
        except KeyError:
            pass
    return text
