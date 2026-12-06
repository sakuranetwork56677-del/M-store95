import asyncio
import logging
import re
from urllib.parse import quote
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import CommandStart
from aiogram.types import WebAppInfo, InlineKeyboardMarkup, InlineKeyboardButton, LabeledPrice, PreCheckoutQuery

BOT_TOKEN = "9066319615:AAG1mfcrHGrABI-Xv0bTNVn12pause-t1lg"
ADMIN_ID = 8960284092

# Вставь сюда свою скопированную ссылку из CloudTips (внутри кавычек):
CLOUDTIPS_URL = "https://pay.cloudtips.ru/p/4f7a01bd"

WEBAPP_URL = "https://" + "sakuranetwork56677-del.github.io" + "/M-store95/store.html"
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
            "Устанавливайте 


