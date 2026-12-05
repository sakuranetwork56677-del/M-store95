import asyncio
import logging
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import CommandStart
from aiogram.types import WebAppInfo, InlineKeyboardMarkup, InlineKeyboardButton

BOT_TOKEN = "9066319615:AAFZ0LyTqJE1kf2nnLpyjvJm-uo4B9ziwbk"
ADMIN_ID = 8960284092
WEBAPP_URL = "https://" + "sakuranetwork56677-del.github.io" + "/M-store95/store.html"

logging.basicConfig(level=logging.INFO)
bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

def get_main_kb():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🛍 Открыть магазин M-Store95", web_app=WebAppInfo(url=WEBAPP_URL))],
        [InlineKeyboardButton(text="🔑 Купить сертификат", callback_data="buy_cert"),
         InlineKeyboardButton(text="💬 Поддержка", callback_data="support")]
    ])

@dp.message(CommandStart())
async def cmd_start(message: types.Message):
    args = message.text.split(maxsplit=1)
    if len(args) > 1:
        order_text = args[1]
        await message.answer(
            f"✅ Ваша заявка принята!\n\nЗапрос: <b>{order_text}</b>\n\nМенеджер уже получил уведомление и скоро свяжется с вами для оплаты и выдачи.",
            parse_mode="HTML",
            reply_markup=get_main_kb()
        )
        user = message.from_user
        username = f"@{user.username}" if user.username else f"ID: {user.id}"
        await bot.send_message(
            ADMIN_ID,
            f"🔔 <b>Новая заявка из витрины!</b>\n\n👤 Клиент: {user.full_name} ({username})\n📦 Заказ: <b>{order_text}</b>",
            parse_mode="HTML"
        )
    else:
        await message.answer(
            "👋 Добро пожаловать в <b>M-Store95</b>!\n\nЗдесь можно установить недоступные банки, соцсети, VPN и игры на iPhone без компьютера.\n\nНажмите кнопку ниже, чтобы открыть каталог 👇",
            parse_mode="HTML",
            reply_markup=get_main_kb()
        )

@dp.callback_query(F.data == "buy_cert")
async def process_cert(callback: types.CallbackQuery):
    await callback.message.answer(
        "🔑 <b>Сертификаты разработчика iOS (на 1 год):</b>\n\n• <b>Стандарт (990 ₽)</b> — выпуск до 72 часов.\n• <b>VIP (1 490 ₽)</b> — моментальный выпуск за 15 минут.\n\nНапишите в этот чат, какой тариф выбираете, или откройте витрину.",
        parse_mode="HTML"
    )
    await callback.answer()

@dp.callback_query(F.data == "support")
async def process_support(callback: types.CallbackQuery):
    await callback.message.answer("💬 Напишите ваш вопрос прямо сюда — менеджер ответит в ближайшее время!")
    await callback.answer()

@dp.message()
async def forward_to_admin(message: types.Message):
    if message.from_user.id == ADMIN_ID:
        return
    user = message.from_user
    username = f"@{user.username}" if user.username else f"ID: {user.id}"
    await bot.send_message(
        ADMIN_ID,
        f"📩 <b>Сообщение от клиента</b> {user.full_name} ({username}):\n\n{message.text}",
        parse_mode="HTML"
    )
    await message.answer("✅ Сообщение передано менеджеру! Ожидайте ответа.")

async def main():
    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
