import asyncio
import logging
import re
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import CommandStart, CommandObject
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton, WebAppInfo

# 👇 ВПИШИ СЮДА СВОИ ДАННЫЕ ВНУТРИ КАВЫЧЕК 👇
BOT_TOKEN = "9066319615:AAFV9C43SEmgn3u5aaJsGG_RL6Ke_ewOvPQ"
ADMIN_ID = 8960284092
CLOUDTIPS_URL = "https://pay.cloudtips.ru/p/4f7a01bd"
WEBAPP_URL = WEBAPP_URL = WEBAPP_URL = "https://" + "sakuranetwork56677-del.github.io" + "/M-store95/store.html"

logging.basicConfig(level=logging.INFO)
bot = bot = Bot(token=BOT_TOKEN.strip())
dp = Dispatcher()

def main_kb():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🛍 Открыть каталог M-Store95", web_app=WebAppInfo(url=WEBAPP_URL))],
        [InlineKeyboardButton(text="💬 Поддержка", callback_data="support")]
    ])

@dp.message(CommandStart())
async def cmd_start(message: types.Message, command: CommandObject):
    arg = command.args
    if not arg or arg == "Support":
        if arg == "Support":
            await message.answer("✍️ Напишите ваш вопрос прямо в этот чат — менеджер скоро ответит вам!")
            return
        await message.answer(
            "👋 Добро пожаловать в **M-Store95**!\n\n"
            "Устанавливайте банковские и зарубежные приложения на iPhone без смены iCloud.\n"
            "Нажмите кнопку ниже, чтобы открыть каталог 👇",
            reply_markup=main_kb(),
            parse_mode="Markdown"
        )
        return

    parts = arg.split("_")
    price_str = parts[-1].replace("rub", "").replace("р", "").replace("₽", "")
    item_name = " ".join(parts[:-1]) if len(parts) > 1 else arg
    item_name = item_name.replace("Nabor", "Набор:")

    pay_kb = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text=f"💳 Оплатить {price_str} ₽ (СБП / Карта РФ)", url=CLOUDTIPS_URL)],
        [InlineKeyboardButton(text="✅ Я оплатил(а)", callback_data=f"paid:{message.from_user.id}:{price_str}:{item_name[:30]}")],
        [InlineKeyboardButton(text="🔙 Вернуться в каталог", web_app=WebAppInfo(url=WEBAPP_URL))]
    ])

    await message.answer(
        f"🧾 **Ваш заказ оформлен!**\n\n"
        f"📦 **Товар:** {item_name}\n"
        f"💰 **К оплате:** {price_str} ₽\n\n"
        f"1️⃣ Нажмите кнопку **«Оплатить»** и переведите ровно **{price_str} ₽**.\n"
        f"2️⃣ После перевода нажмите **«✅ Я оплатил(а)»** — мы сразу отправим данные для входа.",
        reply_markup=pay_kb,
        parse_mode="Markdown"
    )

@dp.callback_query(F.data == "support")
async def cb_support(call: types.CallbackQuery):
    await call.message.answer("✍️ Напишите ваш вопрос прямо сюда — менеджер ответит в ближайшее время!")
    await call.answer()

@dp.callback_query(F.data.startswith("paid:"))
async def cb_paid(call: types.CallbackQuery):
    _, uid, price, item = call.data.split(":", 3)
    user = call.from_user
    uname = f"@{user.username}" if user.username else "без юзернейма"

    await call.message.edit_text(
        f"⏳ **Проверяем оплату!**\n\n"
        f"📦 Заказ: **{item}** ({price} ₽)\n"
        f"Менеджер уже получил уведомление и скоро отправит вам логин, пароль и инструкцию прямо в этот чат.",
        parse_mode="Markdown"
    )

    admin_kb = InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(text="✅ Подтвердить оплату", callback_data=f"ok:{uid}"),
            InlineKeyboardButton(text="❌ Не поступила", callback_data=f"no:{uid}")
        ]
    ])

    await bot.send_message(
        ADMIN_ID,
        f"💰 **Новая оплата в M-Store95!**\n\n"
        f"👤 Клиент: {user.full_name} ({uname})\n"
        f"🆔 ID: `{uid}`\n"
        f"📦 Товар: **{item}**\n"
        f"💵 Сумма: **{price} ₽**\n\n"
        f"👉 *Чтобы отправить логин, пароль или код клиенту — просто сделайте свайп (Ответить) на это сообщение!*",
        reply_markup=admin_kb,
        parse_mode="Markdown"
    )
    await call.answer("Заявка отправлена менеджеру!")

@dp.callback_query(F.data.startswith("ok:"))
async def cb_ok(call: types.CallbackQuery):
    uid = int(call.data.split(":")[1])
    await bot.send_message(
        uid,
        "🎉 **Оплата подтверждена!**\n\n"
        "Готовим доступ к аккаунту App Store. Сейчас пришлём логин, пароль и инструкцию в этот чат 👇",
        parse_mode="Markdown"
    )
    await call.message.edit_text(
        call.message.text + "\n\n✅ **Оплата подтверждена!** (Сделайте свайп/Reply на это сообщение, чтобы отправить клиенту логин, пароль и 6-значный код)",
        parse_mode="Markdown"
    )
    await call.answer("Клиенту отправлено уведомление!")

@dp.callback_query(F.data.startswith("no:"))
async def cb_no(call: types.CallbackQuery):
    uid = int(call.data.split(":")[1])
    await bot.send_message(
        uid,
        "⚠️ **Платёж пока не поступил.**\n\n"
        "Пожалуйста, проверьте перевод или отправьте скриншот чека прямо в этот чат.",
        parse_mode="Markdown"
    )
    await call.message.edit_text(call.message.text + "\n\n❌ **Отмечено как неоплаченное**")
    await call.answer()

@dp.message(F.from_user.id == ADMIN_ID)
async def admin_reply(message: types.Message):
    if message.reply_to_message and message.reply_to_message.text:
        m = re.search(r"ID:\s*(\d+)", message.reply_to_message.text)
        if m:
            uid = int(m.group(1))
            try:
                await message.copy_to(uid)
                await message.reply("✅ Отправлено клиенту!")
            except Exception as e:
                await message.reply(f"⚠️ Не удалось отправить: {e}")

@dp.message()
async def user_msg(message: types.Message):
    if message.from_user.id == ADMIN_ID:
        return
    user = message.from_user
    uname = f"@{user.username}" if user.username else "без юзернейма"
    await bot.send_message(
        ADMIN_ID,
        f"💬 **Сообщение от клиента**\n"
        f"👤 {user.full_name} ({uname})\n"
        f"🆔 ID: `{user.id}`\n\n"
        f"👉 *Сделайте свайп (Ответить) на это сообщение, чтобы ответить клиенту:*",
        parse_mode="Markdown"
    )
    await message.copy_to(ADMIN_ID)
    await message.answer("📩 Сообщение передано менеджеру! Скоро ответим.")

async def main():
    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
