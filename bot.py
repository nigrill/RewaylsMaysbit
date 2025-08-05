import os
import logging
from aiogram import Bot, Dispatcher, executor, types
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
from dotenv import load_dotenv

load_dotenv()

API_TOKEN = os.getenv("BOT_TOKEN")
PAY_AMOUNT = os.getenv("PAY_AMOUNT")
bot = Bot(token=API_TOKEN)
dp = Dispatcher(bot)

users = {}

@dp.message_handler(commands=["start"])
async def start(message: types.Message):
    kb = ReplyKeyboardMarkup(resize_keyboard=True)
    kb.add(KeyboardButton("🚀 Начать"))
    await message.answer("Привет! Добро пожаловать в VIP NFT Lab от Паши Мэйса.\n\nГотов пройти опрос?", reply_markup=kb)

@dp.message_handler(lambda msg: msg.text == "🚀 Начать")
async def handle_start(msg: types.Message):
    users[msg.from_user.id] = {"step": 1}
    await msg.answer("1. Какой у тебя опыт в NFT?")

@dp.message_handler(lambda msg: msg.from_user.id in users)
async def handle_poll(msg: types.Message):
    user = users[msg.from_user.id]
    if user["step"] == 1:
        user["exp"] = msg.text
        user["step"] = 2
        await msg.answer("2. Сколько ты готов инвестировать в NFT?")
    elif user["step"] == 2:
        user["budget"] = msg.text
        user["step"] = 3
        await msg.answer("3. Какие проекты тебе интересны?")
    elif user["step"] == 3:
        user["interest"] = msg.text
        payload = f"nftvip_{msg.from_user.id}"
        pay_link = f"https://t.me/CryptoBot?start=payment-{payload}"
        await msg.answer(f"💸 Оплати {PAY_AMOUNT} USDT через CryptoBot:\n\n{pay_link}\n\nПосле оплаты ты получишь доступ в VIP-канал и сайт с промокодом.")
        del users[msg.from_user.id]

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    executor.start_polling(dp, skip_updates=True)