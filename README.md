# 📚 Kitob Do'koni — Telegram Bot

## 🎯 Bot nima qiladi?

| Mijoz | Kassir |
|-------|--------|
| Kitob nomlarini yozadi | Buyurtmani ko'radi |
| To'lov usulini tanlaydi | Summani kiritadi |
| Tasdiqlashni kutadi | Tasdiqlaydi/Rad etadi |
| Xabar oladi | Mijozga avtomatik xabar ketadi |
| Buyurtmalarini ko'radi | Kunlik hisobot oladi |

---

## 📁 Fayl Strukturasi

```
bookstore_bot/
├── main.py                  # Asosiy fayl
├── config.py                # Sozlamalar (TOKEN, ID lar)
├── requirements.txt         # Kutubxonalar
├── database/
│   └── db.py               # SQLite ma'lumotlar bazasi
├── handlers/
│   ├── customer.py         # Mijoz funksiyalari
│   ├── cashier.py          # Kassir funksiyalari
│   └── admin.py            # Admin funksiyalari
├── keyboards/
│   └── kb.py               # Barcha tugmalar
└── locales/
    └── texts.py            # 🇺🇿 🇷🇺 🇬🇧 Tarjimalar
```

---

## 🚀 O'rnatish va Ishga Tushirish

### 1️⃣ Bot Token olish
1. Telegramda `@BotFather` ga yozing
2. `/newbot` → Bot nomi → Bot username
3. Token nusxalang (masalan: `7123456789:AAF...`)

### 2️⃣ Telegram ID larni aniqlash
1. `@userinfobot` ga `/start` yozing
2. Sizning ID raqamingiz ko'rinadi
3. Kassir va admin ID larini yozing

### 3️⃣ `config.py` ni sozlang
```python
BOT_TOKEN = "7123456789:AAFXXXXXX"  # Shu yerga token

ADMIN_IDS = [
    123456789,  # Sizning Telegram ID
]

CASHIER_IDS = [
    987654321,  # Kassir Telegram ID
]
```

### 4️⃣ Kutubxonalarni o'rnatish
```bash
pip install -r requirements.txt
```

### 5️⃣ Botni ishga tushirish
```bash
python main.py
```

---

## 💡 Ishlatish Tartibi

### 👤 Mijoz uchun:
```
1. /start → Til tanlash → Telefon raqam
2. "📋 Yangi Buyurtma" tugmasi
3. Kitoblarni yozish:
   Python dasturlash - 2 dona
   Ona tili kitobi - 1 dona
4. To'lov usulini tanlash
5. Tasdiqlash → Xabar kutish
```

### 💼 Kassir uchun:
```
1. "💼 Kassir Paneli"
2. Yangi buyurtma kelganda AVTOMATIK xabar keladi
3. ✅ Tasdiqlash → Summa kiriting → Mijozga xabar ketadi
4. ❌ Rad etish → Sabab kiriting → Mijozga xabar ketadi
5. "📊 Kunlik hisobot" — Barcha to'lovlar hisobi
```

### 👑 Admin uchun:
```
1. "👑 Admin Paneli"
2. Kassir qo'shish/ko'rish
3. Statistika
4. Foydalanuvchilar ro'yxati
```

---

## 📊 Kunlik Hisobot Namunasi

```
📊 Kunlik Hisobot — 29.05.2026

📦 Buyurtmalar:
• Jami: 47 ta
• ✅ Tasdiqlangan: 43 ta
• ❌ Rad etilgan: 3 ta
• ⏳ Kutilmoqda: 1 ta

💰 To'lovlar bo'yicha:
• 💵 Naqd: 1,250,000 so'm
• 💳 Karta: 890,000 so'm
• 📱 Click: 340,000 so'm
• 📲 Payme: 125,000 so'm
• 🏦 Bank o'tkazmasi: 0 so'm

💎 JAMI DAROMAD: 2,605,000 so'm
```

---

## 🔧 Server da Ishlatish (VPS/Hosting)

### Systemd service (Linux):
```bash
sudo nano /etc/systemd/system/bookstore-bot.service
```

```ini
[Unit]
Description=Kitob Dukoni Telegram Bot
After=network.target

[Service]
Type=simple
User=ubuntu
WorkingDirectory=/home/ubuntu/bookstore_bot
ExecStart=/usr/bin/python3 main.py
Restart=always
RestartSec=10
Environment=BOT_TOKEN=your_token_here

[Install]
WantedBy=multi-user.target
```

```bash
sudo systemctl enable bookstore-bot
sudo systemctl start bookstore-bot
sudo systemctl status bookstore-bot
```

---

## 🛡️ Xavfsizlik

- Bot token ni hech kim bilan ulashmang
- `config.py` ni `.gitignore` ga qo'shing
- Server da environment variable ishlatish tavsiya etiladi:
```bash
export BOT_TOKEN="your_token"
python main.py
```

---

## 📞 Muammo bo'lsa

1. `bookstore_bot.log` faylini tekshiring
2. `config.py` dagi ID lar to'g'riligini tekshiring
3. Internet aloqasini tekshiring
4. Token to'g'riligini tekshiring
