import asyncio
import logging
import re
from urllib.parse import quote
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import CommandStart
from aiogram.types import WebAppInfo, InlineKeyboardMarkup, InlineKeyboardButton, LabeledPrice, PreCheckoutQuery

BOT_TOKEN = "9066319615:AAF8QkMdlIo8cEYKFilGMpVxZ687IaZOubs "
ADMIN_ID = 8960284092

# Вставь сюда свою скопированную ссылку из CloudTips (внутри кавычек):
CLOUDTIPS_URL = "https://pay.cloudtips.ru/p/4f7a01bd"

WEBAPP_URL = "https://" + "sakuranetwork56677-del.github.io" + "/M-store95/store.html"

logging.basicConfig(level=logging.INFO)
bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

user_orders = {}

def get_main_kb():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🛍 Открыть каталог M-Store95", web_app=WebAppInfo(url=WEBAPP_URL))],
        [InlineKeyboardButton(text="📖 Как проходит установка", callback_data="how_to"),
         InlineKeyboardButton(text="💬 Поддержка", callback_data="support")]
    ])

def build_pay_link(amount: int, title: str):
    sep = "&" if "?" in CLOUDTIPS_URL else "?"
    return f"{CLOUDTIPS_URL}{sep}amount={amount}&comment={quote(title)}"

@dp.message(CommandStart())
async def cmd_start(message: types.Message):
    args = message.text.split(maxsplit=1)
    if len(args) > 1:
        raw_text = args[1]
        price_match = re.search(r"(\d+)\s*₽", raw_text)
        amount = int(price_match.group(1)) if price_match else 790
        title = raw_text.split("|")[0].strip()
        
        user_orders[message.from_user.id] = {"title": title, "amount": amount}
        pay_url = build_pay_link(amount, title)
        
        kb = InlineKeyboardMarkup(inline_keyboard=[
            [InlineKeyboardButton(text=f"💳 Оплатить {amount} ₽ (СБП / Карта РФ)", url=pay_url)],
            [InlineKeyboardButton(text="✅ Я оплатил(а)", callback_data="check_pay")],
            [InlineKeyboardButton(text="⭐️ Оплатить Telegram Stars", callback_data="pay_stars")],
            [InlineKeyboardButton(text="🛍 Вернуться в магазин", web_app=WebAppInfo(url=WEBAPP_URL))]
        ])

        await message.answer(
            f"📦 <b>Ваш заказ:</b> {title}\n"
            f"💰 <b>Сумма к оплате:</b> {amount} ₽\n\n"
            f"1️⃣ Нажмите кнопку <b>«Оплатить»</b> ниже (оплата по СБП или картой без показа личных данных).\n"
            f"2️⃣ После перевода нажмите <b>«✅ Я оплатил(а)»</b> или отправьте скриншот чека сюда 👇",
            parse_mode="HTML",
            reply_markup=kb
        )
    else:
        await message.answer(
            "👋 Добро пожаловать в <b>M-Store95</b>!\n\n"
            "Устанавливайте недоступные банки, соцсети, AI-сервисы и игры на iPhone через «Контент и покупки» — без ПК и выхода из iCloud.\n\n"
            "Откройте витрину и выберите нужное приложение или набор со скидкой 50% 👇",
            parse_mode="HTML",
            reply_markup=get_main_kb()
        )

@dp.callback_query(F.data == "how_to")
async def how_to_install(callback: types.CallbackQuery):
    await callback.message.answer(
        "📖 <b>Как происходит установка:</b>\n\n"
        "1. Вы выбираете приложение (790 ₽) или набор из 5 приложений (1 990 ₽) в каталоге.\n"
        "2. После оплаты получаете логин и пароль от общего аккаунта App Store.\n"
        "3. Заходите в <b>App Store → Профиль → Выйти</b> (из личного iCloud в Настройках выходить НЕ нужно!).\n"
        "4. Входите под выданным аккаунтом, скачиваете приложения и выходите обратно.",
        parse_mode="HTML"
    )
    await callback.answer()

@dp.callback_query(F.data == "check_pay")
async def notify_admin_order(callback: types.CallbackQuery):
    user = callback.from_user
    username = f"@{user.username}" if user.username else f"ID: {user.id}"
    order = user_orders.get(user.id, {"title": "Заказ из каталога", "amount": 790})
    
    admin_kb = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="✅ Подтвердить оплату", callback_data=f"ok_{user.id}"),
         InlineKeyboardButton(text="❌ Не поступила", callback_data=f"no_{user.id}")]
    ])

    await callback.message.answer(
        "⏳ <b>Проверяем оплату!</b>\n\nКак только платёж отобразится, менеджер сразу отправит вам логин, пароль и инструкцию в этот чат.",
        parse_mode="HTML"
    )
    await bot.send_message(
        ADMIN_ID,
        f"💰 <b>Клиент нажал «Я оплатил(а)»!</b>\n\n👤 Клиент: {user.full_name} ({username})\n📦 Заказ: <b>{order['title']}</b>\n💵 Сумма: <b>{order['amount']} ₽</b>\n\nПроверьте поступление в CloudTips / Т-Банке:",
        parse_mode="HTML",
        reply_markup=admin_kb
    )
    await callback.answer()

@dp.message(F.photo | F.document)
async def handle_receipt(message: types.Message):
    if message.from_user.id == ADMIN_ID:
        return
    user = message.from_user
    username = f"@{user.username}" if user.username else f"ID: {user.id}"
    order = user_orders.get(user.id, {"title": "Заказ из каталога", "amount": 790})

    admin_kb = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="✅ Подтвердить оплату", callback_data=f"ok_{user.id}"),
         InlineKeyboardButton(text="❌ Отклонить", callback_data=f"no_{user.id}")]
    ])

    await message.answer("⏳ Чек получен! Проверяем поступление, скоро отправим доступ...")
    await message.forward(ADMIN_ID)
    await bot.send_message(
        ADMIN_ID,
        f"🧾 <b>Чек от клиента!</b>\n\n👤 Клиент: {user.full_name} ({username})\n📦 Заказ: <b>{order['title']}</b> ({order['amount']} ₽)",
        parse_mode="HTML",
        reply_markup=admin_kb
    )

@dp.callback_query(F.data.startswith("ok_"))
async def approve_payment(callback: types.CallbackQuery):
    client_id = int(callback.data.split("_")[1])
    order = user_orders.get(client_id, {"title": "Ваш заказ"})
    await bot.send_message(
        client_id,
        f"🎉 <b>Оплата подтверждена!</b>\n\nВаш заказ (<b>{order['title']}</b>) принят. Менеджер сейчас отправит вам данные для входа в App Store!",
        parse_mode="HTML"
    )
    await callback.message.edit_text(callback.message.text + "\n\n✅ <b>ОПЛАТА ПОДТВЕРЖДЕНА</b>", parse_mode="HTML")
    await callback.answer("Оплата подтверждена!")

@dp.callback_query(F.data.startswith("no_"))
async def reject_payment(callback: types.CallbackQuery):
    client_id = int(callback.data.split("_")[1])
    await bot.send_message(
        client_id,
        "❌ <b>Оплата пока не найдена.</b>\n\nПожалуйста, проверьте, прошёл ли перевод, или отправьте скриншот чека в этот чат.",
        parse_mode="HTML"
    )
    await callback.message.edit_text(callback.message.text + "\n\n❌ <b>НЕ ПОДТВЕРЖДЕНО</b>", parse_mode="HTML")
    await callback.answer("Отклонено")

@dp.callback_query(F.data == "pay_stars")
async def send_stars_invoice(callback: types.CallbackQuery):
    order = user_orders.get(callback.from_user.id, {"title": "Приложение M-Store95", "amount": 790})
    stars_amount = 1100 if order["amount"] >= 1500 else 450
    await bot.send_invoice(
        chat_id=callback.from_user.id,
        title=order["title"],
        description="Оплата заказа в магазине приложений M-Store95",
        payload=f"stars_{callback.from_user.id}",
        currency="XTR",
        prices=[LabeledPrice(label=order["title"], amount=stars_amount)]
    )
    await callback.answer()

@dp.pre_checkout_query()
async def process_pre_checkout(pre_checkout_query: PreCheckoutQuery):
    await bot.answer_pre_checkout_query(pre_checkout_query.id, ok=True)

@dp.message(F.successful_payment)
async def process_successful_payment(message: types.Message):
    user = message.from_user
    username = f"@{user.username}" if user.username else f"ID: {user.id}"
    order = user_orders.get(user.id, {"title": "Заказ из витрины"})
    await message.answer(
        f"🎉 <b>Оплата звёздами прошла успешно!</b>\n\nВаш заказ: <b>{order['title']}</b>\nМенеджер уже получил уведомление и сейчас выдаст доступ!",
        parse_mode="HTML"
    )
    await bot.send_message(
        ADMIN_ID,
        f"⭐️ <b>ОПЛАТА ЗВЁЗДАМИ В БОТЕ!</b>\n\n👤 Клиент: {user.full_name} ({username})\n📦 Товар: <b>{order['title']}</b>",
        parse_mode="HTML"
    )

@dp.callback_query(F.data == "support")
async def process_support(callback: types.CallbackQuery):
    await callback.message.answer("💬 Напишите ваш вопрос прямо в этот чат — менеджер ответит в ближайшее время!")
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
