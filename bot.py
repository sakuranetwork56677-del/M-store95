import asyncio
import logging
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import CommandStart
from aiogram.types import WebAppInfo, InlineKeyboardMarkup, InlineKeyboardButton, LabeledPrice, PreCheckoutQuery

BOT_TOKEN = " 9066319615:AAF8QkMdlIo8cEYKFilGMpVxZ687IaZOubs "
ADMIN_ID = 8960284092
PAYMENT_DETAILS = "📱 СБП: +7 966 196 18 88 (Т-Банк)\n👤 Получатель: Милана И."
WEBAPP_URL = "https://" + "sakuranetwork56677-del.github.io" + "/M-store95/store.html"

logging.basicConfig(level=logging.INFO)
bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

user_orders = {}
waiting_receipt = set()

def get_main_kb():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🛍 Открыть магазин M-Store95", web_app=WebAppInfo(url=WEBAPP_URL))],
        [InlineKeyboardButton(text="🔑 Купить сертификат", callback_data="buy_cert"),
         InlineKeyboardButton(text="💬 Поддержка", callback_data="support")]
    ])

def get_pay_kb():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="💳 Перевод на карту / СБП", callback_data="pay_sbp")],
        [InlineKeyboardButton(text="⭐️ Оплатить Telegram Stars", callback_data="pay_stars")],
        [InlineKeyboardButton(text="🛍 Вернуться в магазин", web_app=WebAppInfo(url=WEBAPP_URL))]
    ])

@dp.message(CommandStart())
async def cmd_start(message: types.Message):
    args = message.text.split(maxsplit=1)
    if len(args) > 1:
        order_text = args[1]
        user_orders[message.from_user.id] = order_text
        await message.answer(
            f"📦 Вы выбрали: <b>{order_text}</b>\n\nВыберите удобный способ оплаты 👇",
            parse_mode="HTML",
            reply_markup=get_pay_kb()
        )
    else:
        await message.answer(
            "👋 Добро пожаловать в <b>M-Store95</b>!\n\nЗдесь можно установить недоступные банки, соцсети, VPN и игры на iPhone без компьютера.\n\nНажмите кнопку ниже, чтобы открыть каталог 👇",
            parse_mode="HTML",
            reply_markup=get_main_kb()
        )

@dp.callback_query(F.data == "buy_cert")
async def process_cert(callback: types.CallbackQuery):
    kb = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="Стандарт (990 ₽)", callback_data="cert_std")],
        [InlineKeyboardButton(text="VIP Моментальный (1 490 ₽)", callback_data="cert_vip")]
    ])
    await callback.message.answer(
        "🔑 <b>Выберите тариф сертификата разработчика iOS (на 1 год):</b>\n\n• <b>Стандарт (990 ₽)</b> — выпуск до 72 часов.\n• <b>VIP (1 490 ₽)</b> — выпуск за 15 минут без ожидания.",
        parse_mode="HTML",
        reply_markup=kb
    )
    await callback.answer()

@dp.callback_query(F.data.in_({"cert_std", "cert_vip"}))
async def select_cert(callback: types.CallbackQuery):
    title = "Сертификат Стандарт — 990 ₽" if callback.data == "cert_std" else "VIP сертификат — 1 490 ₽"
    user_orders[callback.from_user.id] = title
    await callback.message.answer(
        f"📦 Вы выбрали: <b>{title}</b>\n\nВыберите способ оплаты 👇",
        parse_mode="HTML",
        reply_markup=get_pay_kb()
    )
    await callback.answer()

@dp.callback_query(F.data == "pay_sbp")
async def send_sbp_details(callback: types.CallbackQuery):
    order = user_orders.get(callback.from_user.id, "Заказ M-Store95")
    waiting_receipt.add(callback.from_user.id)
    await callback.message.answer(
        f"💳 <b>Оплата переводом (СБП / Карта)</b>\n\n"
        f"📦 Товар: <b>{order}</b>\n\n"
        f"<b>Реквизиты для перевода:</b>\n{PAYMENT_DETAILS}\n\n"
        f"📸 <b>После перевода отправьте скриншот или PDF-чек прямо в этот чат!</b>",
        parse_mode="HTML"
    )
    await callback.answer()

@dp.message(F.photo | F.document)
async def handle_receipt(message: types.Message):
    if message.from_user.id == ADMIN_ID:
        return
    user = message.from_user
    username = f"@{user.username}" if user.username else f"ID: {user.id}"
    order = user_orders.get(user.id, "Заказ из витрины")
    waiting_receipt.discard(user.id)

    admin_kb = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="✅ Подтвердить оплату", callback_data=f"ok_{user.id}"),
         InlineKeyboardButton(text="❌ Отклонить", callback_data=f"no_{user.id}")]
    ])

    await message.answer("⏳ Чек получен! Проверяем поступление средств, это займёт пару минут...")
    await message.forward(ADMIN_ID)
    await bot.send_message(
        ADMIN_ID,
        f"🧾 <b>Новый чек на проверку!</b>\n\n👤 Клиент: {user.full_name} ({username})\n📦 Заказ: <b>{order}</b>",
        parse_mode="HTML",
        reply_markup=admin_kb
    )

@dp.callback_query(F.data.startswith("ok_"))
async def approve_payment(callback: types.CallbackQuery):
    client_id = int(callback.data.split("_")[1])
    order = user_orders.get(client_id, "Ваш заказ")
    await bot.send_message(
        client_id,
        f"🎉 <b>Оплата подтверждена!</b>\n\nВаш заказ (<b>{order}</b>) принят в работу. Менеджер сейчас отправит вам инструкцию и файлы!",
        parse_mode="HTML"
    )
    await callback.message.edit_text(callback.message.text + "\n\n✅ <b>ОПЛАТА ПОДТВЕРЖДЕНА</b>", parse_mode="HTML")
    await callback.answer("Оплата подтверждена!")

@dp.callback_query(F.data.startswith("no_"))
async def reject_payment(callback: types.CallbackQuery):
    client_id = int(callback.data.split("_")[1])
    await bot.send_message(
        client_id,
        "❌ <b>Оплата не подтверждена.</b>\n\nПеревод не найден или сумма не совпадает. Проверьте чек и отправьте его повторно либо напишите в поддержку.",
        parse_mode="HTML"
    )
    await callback.message.edit_text(callback.message.text + "\n\n❌ <b>ОТКЛОНЕНО</b>", parse_mode="HTML")
    await callback.answer("Оплата отклонена")

@dp.callback_query(F.data == "pay_stars")
async def send_stars_invoice(callback: types.CallbackQuery):
    order = user_orders.get(callback.from_user.id, "Заказ M-Store95")
    stars_amount = 850 if "VIP" in order else 550
    await bot.send_invoice(
        chat_id=callback.from_user.id,
        title=order,
        description="Оплата заказа в магазине приложений M-Store95",
        payload=f"stars_{callback.from_user.id}",
        currency="XTR",
        prices=[LabeledPrice(label=order, amount=stars_amount)]
    )
    await callback.answer()

@dp.pre_checkout_query()
async def process_pre_checkout(pre_checkout_query: PreCheckoutQuery):
    await bot.answer_pre_checkout_query(pre_checkout_query.id, ok=True)

@dp.message(F.successful_payment)
async def process_successful_payment(message: types.Message):
    user = message.from_user
    username = f"@{user.username}" if user.username else f"ID: {user.id}"
    order = user_orders.get(user.id, "Заказ из витрины")
    await message.answer(
        f"🎉 <b>Оплата звёздами прошла успешно!</b>\n\nВаш заказ: <b>{order}</b>\nМенеджер скоро свяжется с вами для выдачи!",
        parse_mode="HTML"
    )
    await bot.send_message(
        ADMIN_ID,
        f"⭐️ <b>ОПЛАТА ЗВЁЗДАМИ В БОТЕ!</b>\n\n👤 Клиент: {user.full_name} ({username})\n📦 Товар: <b>{order}</b>",
        parse_mode="HTML"
    )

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
