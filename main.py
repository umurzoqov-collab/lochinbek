"""
📚 Kitob Do'koni - Telegram Bot
Asosiy fayl
"""

import asyncio
import logging
from aiogram import Bot, Dispatcher
from aiogram.fsm.storage.memory import MemoryStorage
from aiogram.types import BotCommand

from config import BOT_TOKEN
from handlers.customer import router as customer_router
from handlers.cashier import router as cashier_router
from handlers.admin import router as admin_router
from database.db import init_db

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)


async def set_commands(bot: Bot):
    await bot.set_my_commands([
        BotCommand(command="start", description="🚀 Boshlash / Начать / Start"),
        BotCommand(command="new_order", description="📋 Yangi buyurtma"),
        BotCommand(command="my_orders", description="📦 Mening buyurtmalarim"),
        BotCommand(command="cashier", description="💼 Kassir paneli"),
        BotCommand(command="admin", description="👑 Admin paneli"),
        BotCommand(command="help", description="❓ Yordam"),
        BotCommand(command="lang", description="🌐 Til / Language"),
    ])


async def main():
    # DB ni ishga tushirish
    await init_db()
    
    bot = Bot(token=BOT_TOKEN)
    storage = MemoryStorage()
    dp = Dispatcher(storage=storage)

    # Routerlarni qo'shish
    dp.include_router(admin_router)
    dp.include_router(cashier_router)
    dp.include_router(customer_router)

    await set_commands(bot)
    
    logger.info("🚀 Bot ishga tushdi!")
    
    await dp.start_polling(bot, allowed_updates=dp.resolve_used_update_types())


if __name__ == "__main__":
    asyncio.run(main())
