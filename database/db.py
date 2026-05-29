"""
🗄️ Ma'lumotlar bazasi moduli (SQLite)
"""

import aiosqlite
import logging
from datetime import datetime

DB_PATH = "bookstore.db"
logger = logging.getLogger(__name__)


async def init_db():
    """Bazani yaratish va jadvallarni sozlash"""
    async with aiosqlite.connect(DB_PATH) as db:
        # Foydalanuvchilar jadvali
        await db.execute("""
            CREATE TABLE IF NOT EXISTS users (
                user_id INTEGER PRIMARY KEY,
                username TEXT,
                full_name TEXT,
                phone TEXT,
                language TEXT DEFAULT 'uz',
                role TEXT DEFAULT 'customer',
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
        """)

        # Buyurtmalar jadvali
        await db.execute("""
            CREATE TABLE IF NOT EXISTS orders (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                order_number TEXT UNIQUE,
                customer_id INTEGER,
                customer_name TEXT,
                customer_phone TEXT,
                items TEXT,
                total_amount REAL DEFAULT 0,
                payment_method TEXT,
                status TEXT DEFAULT 'pending',
                cashier_id INTEGER,
                cashier_note TEXT,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP,
                updated_at TEXT DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (customer_id) REFERENCES users(user_id)
            )
        """)

        # Kassir hisobotlari jadvali
        await db.execute("""
            CREATE TABLE IF NOT EXISTS cashier_reports (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                cashier_id INTEGER,
                date TEXT,
                total_orders INTEGER DEFAULT 0,
                total_amount REAL DEFAULT 0,
                cash_amount REAL DEFAULT 0,
                card_amount REAL DEFAULT 0,
                click_amount REAL DEFAULT 0,
                payme_amount REAL DEFAULT 0,
                transfer_amount REAL DEFAULT 0,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
        """)

        await db.commit()
        logger.info("✅ Ma'lumotlar bazasi muvaffaqiyatli ishga tushdi")


async def get_user(user_id: int):
    async with aiosqlite.connect(DB_PATH) as db:
        db.row_factory = aiosqlite.Row
        async with db.execute(
            "SELECT * FROM users WHERE user_id = ?", (user_id,)
        ) as cursor:
            return await cursor.fetchone()


async def create_or_update_user(user_id: int, username: str, full_name: str, language: str = "uz"):
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute("""
            INSERT INTO users (user_id, username, full_name, language)
            VALUES (?, ?, ?, ?)
            ON CONFLICT(user_id) DO UPDATE SET
                username = excluded.username,
                full_name = excluded.full_name
        """, (user_id, username, full_name, language))
        await db.commit()


async def update_user_language(user_id: int, language: str):
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute(
            "UPDATE users SET language = ? WHERE user_id = ?", (language, user_id)
        )
        await db.commit()


async def update_user_phone(user_id: int, phone: str):
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute(
            "UPDATE users SET phone = ? WHERE user_id = ?", (phone, user_id)
        )
        await db.commit()


async def set_user_role(user_id: int, role: str):
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute(
            "UPDATE users SET role = ? WHERE user_id = ?", (role, user_id)
        )
        await db.commit()


def generate_order_number() -> str:
    """Buyurtma raqamini generatsiya qilish"""
    now = datetime.now()
    return f"KD-{now.strftime('%Y%m%d')}-{now.strftime('%H%M%S')}"


async def create_order(customer_id: int, customer_name: str, customer_phone: str,
                       items: str, payment_method: str) -> int:
    order_number = generate_order_number()
    async with aiosqlite.connect(DB_PATH) as db:
        cursor = await db.execute("""
            INSERT INTO orders 
            (order_number, customer_id, customer_name, customer_phone, items, payment_method, status)
            VALUES (?, ?, ?, ?, ?, ?, 'pending')
        """, (order_number, customer_id, customer_name, customer_phone, items, payment_method))
        await db.commit()
        return cursor.lastrowid


async def get_order(order_id: int):
    async with aiosqlite.connect(DB_PATH) as db:
        db.row_factory = aiosqlite.Row
        async with db.execute("SELECT * FROM orders WHERE id = ?", (order_id,)) as cursor:
            return await cursor.fetchone()


async def get_customer_orders(customer_id: int, limit: int = 10):
    async with aiosqlite.connect(DB_PATH) as db:
        db.row_factory = aiosqlite.Row
        async with db.execute("""
            SELECT * FROM orders WHERE customer_id = ? 
            ORDER BY created_at DESC LIMIT ?
        """, (customer_id, limit)) as cursor:
            return await cursor.fetchall()


async def get_pending_orders():
    async with aiosqlite.connect(DB_PATH) as db:
        db.row_factory = aiosqlite.Row
        async with db.execute("""
            SELECT * FROM orders WHERE status = 'pending'
            ORDER BY created_at ASC
        """) as cursor:
            return await cursor.fetchall()


async def update_order_status(order_id: int, status: str, cashier_id: int = None, note: str = None):
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute("""
            UPDATE orders SET 
                status = ?,
                cashier_id = COALESCE(?, cashier_id),
                cashier_note = COALESCE(?, cashier_note),
                updated_at = CURRENT_TIMESTAMP
            WHERE id = ?
        """, (status, cashier_id, note, order_id))
        await db.commit()


async def update_order_amount(order_id: int, amount: float):
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute(
            "UPDATE orders SET total_amount = ? WHERE id = ?", (amount, order_id)
        )
        await db.commit()


async def get_daily_stats(date: str = None):
    if not date:
        date = datetime.now().strftime("%Y-%m-%d")
    async with aiosqlite.connect(DB_PATH) as db:
        db.row_factory = aiosqlite.Row
        async with db.execute("""
            SELECT 
                COUNT(*) as total_orders,
                SUM(total_amount) as total_amount,
                SUM(CASE WHEN payment_method='cash' THEN total_amount ELSE 0 END) as cash_amount,
                SUM(CASE WHEN payment_method='card' THEN total_amount ELSE 0 END) as card_amount,
                SUM(CASE WHEN payment_method='click' THEN total_amount ELSE 0 END) as click_amount,
                SUM(CASE WHEN payment_method='payme' THEN total_amount ELSE 0 END) as payme_amount,
                SUM(CASE WHEN payment_method='transfer' THEN total_amount ELSE 0 END) as transfer_amount,
                COUNT(CASE WHEN status='confirmed' OR status='paid' THEN 1 END) as confirmed_orders,
                COUNT(CASE WHEN status='rejected' THEN 1 END) as rejected_orders,
                COUNT(CASE WHEN status='pending' THEN 1 END) as pending_orders
            FROM orders 
            WHERE DATE(created_at) = ? AND status IN ('confirmed', 'paid', 'rejected')
        """, (date,)) as cursor:
            return await cursor.fetchone()


async def get_all_orders_today():
    today = datetime.now().strftime("%Y-%m-%d")
    async with aiosqlite.connect(DB_PATH) as db:
        db.row_factory = aiosqlite.Row
        async with db.execute("""
            SELECT * FROM orders 
            WHERE DATE(created_at) = ?
            ORDER BY created_at DESC
        """, (today,)) as cursor:
            return await cursor.fetchall()
