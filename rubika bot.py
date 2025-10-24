import requests
import time

# توکن دریافتی از BotFather روبیکا
TOKEN = "EBHID0NPXUMSDQJHCCHMZYTHMMNUCMHXEZWAGRWJNRFEEMLOHGHELCSAPVQXOVQW"
API_URL = f"https://botapi.rubika.ir/v3/{TOKEN}/"

# دریافت پیام‌های جدید
def get_updates():
    try:
        res = requests.get(API_URL + "getUpdates")
        return res.json()
    except:
        return {}

# ارسال پیام به گروه یا کاربر
def send_message(chat_id, text):
    payload = {"chat_id": chat_id, "text": text}
    requests.post(API_URL + "sendMessage", json=payload)

# حذف پیام خاص
def delete_message(chat_id, message_id):
    payload = {"chat_id": chat_id, "message_id": message_id}
    requests.post(API_URL + "deleteMessage", json=payload)

# اجرای اصلی ربات
def main():
    last_update_id = None
    while True:
        updates = get_updates()
        for update in updates.get("result", []):
            message = update.get("message", {})
            chat_id = message.get("chat_id")
            text = message.get("text", "")
            message_id = message.get("message_id")

            # جلوگیری از پردازش تکراری
            if last_update_id == update["update_id"]:
                continue
            last_update_id = update["update_id"]

            # خوش‌آمدگویی
            if text == "/start":
                send_message(chat_id, "سلام! من ربات مدیریت گروه هستم. خوش اومدی 🌟")

            # حذف لینک
            if "http" in text or "www" in text:
                delete_message(chat_id, message_id)
                send_message(chat_id, "⛔ ارسال لینک ممنوع است!")

            # پاسخ به پیام خاص
            if "سلام" in text:
                send_message(chat_id, "سلام عزیز! چطور می‌تونم کمکت کنم؟ 😊")

        time.sleep(1)

if __name__ == "__main__":
    main()
