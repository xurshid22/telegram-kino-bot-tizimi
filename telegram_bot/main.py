import asyncio
import logging
import sys
from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode

from config import settings
from database import init_db
from handlers import user_router, admin_router

# Loglarni sozlash
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    handlers=[
        logging.StreamHandler(sys.stdout)
    ]
)

async def main():
    # Ma'lumotlar bazasini ishga tushirish
    await init_db()
    
    # Bot va Dispatcher ob'ektlarini yaratish
    bot = Bot(
        token=settings.BOT_TOKEN, 
        default=DefaultBotProperties(parse_mode=ParseMode.HTML)
    )
    dp = Dispatcher()
    
    # Routerlarni ulash (admin router birinchi bo'lishi kerakki, user router F.text filteri uni to'sib qo'ymasin)
    dp.include_router(admin_router)
    dp.include_router(user_router)
    
    # Botni ishga tushirish (Long Polling)
    logging.info("Kino bot muvaffaqiyatli ishga tushdi!")
    try:
        await dp.start_polling(bot)
    finally:
        await bot.session.close()

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except (KeyboardInterrupt, SystemExit):
        logging.info("Bot to'xtatildi!")
