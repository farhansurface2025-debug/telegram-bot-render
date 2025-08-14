# ربات تلگرام با Webhook برای Render (ساده، پایدار، همیشه آنلاین روی سرور)
# Flask + python-telegram-bot v13 + gunicorn
# اجرا روی Render: با Procfile و فرمان gunicorn
import os
from flask import Flask, request
import telegram

TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN", "").strip()
if not TOKEN:
    raise RuntimeError("TELEGRAM_BOT_TOKEN تنظیم نشده است (Environment Variable).")

bot = telegram.Bot(token=TOKEN)
app = Flask(__name__)

@app.route("/" + TOKEN, methods=["POST"])
def webhook() -> str:
    """مسیر وبهوک: تلگرام آپدیت‌ها را به این آدرس POST می‌کند."""
    update = telegram.Update.de_json(request.get_json(force=True), bot)

    # فقط پیام‌های متنی را ساده پاسخ می‌دهیم (برای نمونه‌کار کافی است)
    if update.message:
        chat_id = update.message.chat.id
        text = update.message.text or ""

        if text == "/start":
            bot.send_message(chat_id=chat_id, text="سلام! من روی Render مستقرم و همیشه فعالم ✨\nهر پیامی بفرستی، همونو برمی‌گردونم.")
        else:
            bot.send_message(chat_id=chat_id, text=f"شما گفتید: {text}")

    return "ok"

@app.route("/", methods=["GET"])
def index() -> str:
    # صفحهٔ وضعیت سرویس
    return "OK — Telegram bot is running."

if __name__ == "__main__":
    # اجرای محلی (برای تست)، روی Render از gunicorn استفاده می‌شود.
    port = int(os.environ.get("PORT", "5000"))
    app.run(host="0.0.0.0", port=port, debug=False)