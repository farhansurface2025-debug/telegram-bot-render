# ربات تلگرام با Webhook برای Render (نسخهٔ ساده و پایدار)

این پروژه یک ربات تلگرام مینیمال است که با Flask و `python-telegram-bot` کار می‌کند
و برای دیپلوی روی **Render** آماده شده. پاسخ‌ها ساده‌اند (اکو + پیام خوشامد).
برای نمونه‌کار و همیشه‌-آنلاین بودن روی سرور مناسبه.

## فایل‌ها
- `bot.py` — کد اصلی (Flask + وبهوک)
- `requirements.txt` — وابستگی‌ها
- `Procfile` — فرمان اجرا برای Render (gunicorn)
- `.env.example` — فقط نمونهٔ متغیر محیطی (روی Render دستی وارد می‌کنید)

---

## مراحل دیپلوی (قدم‌به‌قدم)
1) **یک ریپوی جدید در GitHub بسازید.**
   - وارد حساب GitHub شوید → دکمهٔ **New** → یک نام مثل `telegram-bot-render` بگذارید → **Public** → Create.
   - داخل ریپو، **Add file → Upload files** را بزنید و **محتویات** این پوشه (فایل‌ها) را Drag & Drop کنید.
     *نکته: خود پوشه را نکشید؛ فایل‌های داخلش را آپلود کنید.*
   - پایین صفحه **Commit changes** را بزنید.

2) **ساخت سرویس روی Render**
   - به render.com بروید و با GitHub وارد شوید.
   - **New + → Web Service** را بزنید.
   - ریپوی همین پروژه را انتخاب کنید.
   - Branch: `main`
   - Runtime: Python (خود Render تشخیص می‌دهد)
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `gunicorn -w 1 -b 0.0.0.0:$PORT bot:app`
   - Environment Variables → **Add**:
     - Key: `TELEGRAM_BOT_TOKEN` | Value: *توکن BotFather شما*
   - Create Web Service → صبر کنید تا Deploy تمام شود.

3) **تنظیم Webhook در تلگرام**
   - بعد از Deploy، در داشبورد Render آدرس سرویس را کپی کنید (مثلاً `https://yourapp.onrender.com`).

   - آدرس وبهوک باید این‌طوری باشد: `<SERVICE_URL>/<TOKEN>`

   - در مرورگر باز کنید (یا با curl بزنید):

     ```

     https://api.telegram.org/bot<TOKEN>/setWebhook?url=<SERVICE_URL>/<TOKEN>

     ```

     مثال:

     ```

     https://api.telegram.org/bot123456:ABCDEF/setWebhook?url=https://yourapp.onrender.com/123456:ABCDEF

     ```

4) **تست**
   - در تلگرام به ربات خودتان بروید → **Start** بزنید → پیام بفرستید.
   - باید پاسخ «شما گفتید: ...» بگیرید.

---
## دستورات مفید اشکال‌زدایی
- بررسی وضعیت وبهوک:

  ```

  https://api.telegram.org/bot<TOKEN>/getWebhookInfo

  ```
- حذف وبهوک (اگر آدرس را اشتباه دادید):

  ```

  https://api.telegram.org/bot<TOKEN>/deleteWebhook

  ```

## نکته درباره پلن رایگان
سرویس رایگان معمولاً بعد از مدتی بی‌کاری **Sleep** می‌شود و با اولین پیام بعدی **بیدار** می‌شود.
این طبیعی‌ست و فقط پیام اول چند ثانیه دیرتر پاسخ می‌گیرد.