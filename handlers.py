import re
from aiogram import Router, types, F
from aiogram.filters import CommandStart, CommandObject
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton, WebAppInfo

router = Router()

def setup_handlers(admin_id: int, cloudtips_url: str, webapp_url: str):
    def main_kb():
        return InlineKeyboardMarkup(inline_keyboard=[
            [InlineKeyboardButton(text="🛍 Открыть каталог M-Store95", web_app=WebAppInfo(url=webapp_url))],
            [InlineKeyboardButton(text="💬 Поддержка", url="https://" + "t.me" + "/FHM095")]

        ])

    @router.message(CommandStart())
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
            [InlineKeyboardButton(text=f"💳 Оплатить {price_str} ₽ (СБП / Карта РФ)", url=cloudtips_url)],
            [InlineKeyboardButton(text="✅ Я оплатил(а)", callback_data=f"paid:{message.from_user.id}:{price_str}:{item_name[:30]}")],
            [InlineKeyboardButton(text="🔙 Вернуться в каталог", web_app=WebAppInfo(url=webapp_url))]
        ])

        await message.answer(
            f"🧾 **Ваш заказ оформлен!**\n\n"
            f"📦 **Товар:** {item_name}\n"
            f"💰 **К оплате:** {price_str} ₽\n\n"
            f"1️⃣ Нажмите кнопку **«Оплатить»** и переведите ровно **{price_str} ₽**.\n"
            f"2️⃣ После перевода нажмите **«✅ Я оплатил(а)»** — инструкция и доступ сразу придут сюда.",
            reply_markup=pay_kb,
            parse_mode="Markdown"
        )

    @router.callback_query(F.data == "support")
    async def cb_support(call: types.CallbackQuery):
        await call.message.answer("✍️ Напишите ваш вопрос прямо сюда — менеджер ответит в ближайшее время!")
        await call.answer()

    @router.callback_query(F.data.startswith("paid:"))
    async def cb_paid(call: types.CallbackQuery):
        _, uid, price, item = call.data.split(":", 3)
        user = call.from_user
        uname = f"@{user.username}" if user.username else "без юзернейма"

        await call.message.edit_text(
            f"⏳ **Проверяем оплату!**\n\n"
            f"📦 Заказ: **{item}** ({price} ₽)\n"
            f"Менеджер уже получил уведомление — скоро сюда придёт инструкция и данные для входа.",
            parse_mode="Markdown"
        )

        admin_kb = InlineKeyboardMarkup(inline_keyboard=[
            [
                InlineKeyboardButton(text="✅ Подтвердить оплату", callback_data=f"ok:{uid}"),
                InlineKeyboardButton(text="❌ Не поступила", callback_data=f"no:{uid}")
            ]
        ])

        await call.bot.send_message(
            admin_id,
            f"💰 **Новая оплата в M-Store95!**\n\n"
            f"👤 Клиент: {user.full_name} ({uname})\n"
            f"🆔 ID: `{uid}`\n"
            f"📦 Товар: **{item}**\n"
            f"💵 Сумма: **{price} ₽**\n\n"
            f"👉 *Нажмите «Подтвердить оплату» — бот сам отправит клиенту инструкцию!*",
            reply_markup=admin_kb,
            parse_mode="Markdown"
        )
        await call.answer("Заявка отправлена менеджеру!")

    @router.callback_query(F.data.startswith("ok:"))
    async def cb_ok(call: types.CallbackQuery):
        uid = int(call.data.split(":")[1])
        code_btn = InlineKeyboardMarkup(inline_keyboard=[
            [InlineKeyboardButton(text="📩 Запросить 6-значный код", callback_data="need_code")]
        ])
        await call.bot.send_message(
            uid,
            "🎉 **Оплата подтверждена!**\n\n"
            "⚠️ **ВАЖНО! Входить ТОЛЬКО через приложение App Store!**\n"
            "В «Настройки» телефона (iCloud) входить КАТЕГОРИЧЕСКИ ЗАПРЕЩЕНО!\n\n"
            "📲 **Пошаговая инструкция:**\n"
            "1. Откройте синий значок **App Store** на iPhone.\n"
            "2. Нажмите на иконку профиля справа сверху → пролистайте вниз → **«Выйти»**.\n"
            "3. Поднимитесь вверх и введите логин и пароль (сейчас отправим следующим сообщением 👇).\n"
            "4. Когда iPhone запросит код подтверждения — нажмите кнопку **«📩 Запросить 6-значный код»** ниже.\n"
            "5. После скачивания приложения из раздела «Приложения / Покупки» обязательно выйдите из нашего аккаунта.",
            reply_markup=code_btn,
            parse_mode="Markdown"
        )
        await call.message.edit_text(
            call.message.text + "\n\n✅ **Оплата подтверждена! Инструкция отправлена клиенту.**\n👉 *Теперь сделайте свайп (Ответить) на это сообщение и вставьте логин и пароль:*",
            parse_mode="Markdown"
        )
        await call.answer("Инструкция отправлена клиенту!")

    @router.callback_query(F.data == "need_code")
    async def cb_need_code(call: types.CallbackQuery):
        user = call.from_user
        uname = f"@{user.username}" if user.username else "без юзернейма"
        await call.bot.send_message(
            admin_id,
            f"🔑 **Клиент ждёт 6-значный код!**\n"
            f"👤 {user.full_name} ({uname})\n"
            f"🆔 ID: `{user.id}`\n\n"
            f"👉 *Сделайте свайп (Ответить) на это сообщение и отправьте 6 цифр:*",
            parse_mode="Markdown"
        )
        await call.answer("Запрос отправлен! Ожидайте код в чате.", show_alert=True)

    @router.callback_query(F.data.startswith("no:"))
    async def cb_no(call: types.CallbackQuery):
        uid = int(call.data.split(":")[1])
        await call.bot.send_message(
            uid,
            "⚠️ **Платёж пока не поступил.**\n\n"
            "Пожалуйста, проверьте перевод или отправьте скриншот чека прямо в этот чат.",
            parse_mode="Markdown"
        )
        await call.message.edit_text(call.message.text + "\n\n❌ **Отмечено как неоплаченное**")
        await call.answer()

    @router.message(F.from_user.id == admin_id)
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

    @router.message()
    async def user_msg(message: types.Message):
        if message.from_user.id == admin_id:
            return
        user = message.from_user
        uname = f"@{user.username}" if user.username else "без юзернейма"
        await call.bot.send_message(
            admin_id,
            f"💬 **Сообщение от клиента**\n"
            f"👤 {user.full_name} ({uname})\n"
            f"🆔 ID: `{user.id}`\n\n"
            f"👉 *Сделайте свайп (Ответить) на это сообщение, чтобы ответить клиенту:*",
            parse_mode="Markdown"
        )
        await message.copy_to(admin_id)
        await message.bot.send_message( "📩 Сообщение передано менеджеру! Скоро ответим.")

    return router
