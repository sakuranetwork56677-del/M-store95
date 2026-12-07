import asyncio
import logging
from aiogram import Bot, Dispatcher
from handlers import setup_handlers

BOT_TOKEN = "ВСТАВЬ_СЮДА_НОВЫЙ_ТОКЕН"
ADMIN_ID = 123456789
CLOUDTIPS_URL = "ВСТАВЬ_СЮДА_ССЫЛКУ_CLOUDTIPS"
WEBAPP_URL = "https://" + "sakuranetwork56677-del.github.io" + "/M-store95/store.html"

logging.basicConfig(level=logging.INFO)
bot = Bot(token=BOT_TOKEN.strip())
dp = Dispatcher()
dp.include_router(setup_handlers(ADMIN_ID, CLOUDTIPS_URL, WEBAPP_URL))

async def main():
    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
