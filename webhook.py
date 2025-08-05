import os
from flask import Flask, request
from aiogram import Bot
from dotenv import load_dotenv

load_dotenv()
app = Flask(__name__)

bot = Bot(token=os.getenv("BOT_TOKEN"))
CHANNEL_ID = int(os.getenv("CHANNEL_ID"))
WEBSITE_URL = os.getenv("WEBSITE_URL")
PROMO_CODE = os.getenv("PROMO_CODE")

@app.route("/", methods=["GET"])
def home():
    return "Webhook is alive!"

@app.route("/webhook", methods=["POST"])
async def handle_webhook():
    data = request.json
    if data.get("status") == "success":
        payload = data.get("payload")
        if payload and payload.startswith("nftvip_"):
            user_id = int(payload.split("_")[1])
            await bot.send_message(
                user_id,
                f"✅ Оплата прошла успешно!\n\n🔗 Сайт: {WEBSITE_URL}\n🎁 Промокод: {PROMO_CODE}"
            )
            await bot.add_chat_member(CHANNEL_ID, user_id)
    return "ok"