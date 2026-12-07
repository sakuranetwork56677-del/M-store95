import asyncio
import logging
from aiogram import Bot, Dispatcher
from handlers import setup_handlers

BOT_TOKEN =  "9066319615:AAGTAxWXXicBQVrFFHkWzURvtp5Pf1v0vts"
ADMIN_ID = 8960284092
CLOUDTIPS_URL = "https://pay.cloudtips.ru/p/4f7a01bd"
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
