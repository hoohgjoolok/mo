from flet import *
import requests

# ضع التوكن والـ chat_id هنا
BOT_TOKEN = "7988955212:AAFqpIpyQ1MlQ-sASLG0oMRLu4vMhkZNGDk"
CHAT_ID = "5739065274"

def send_telegram_message(message):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    payload = {
        "chat_id": CHAT_ID,
        "text": message
    }
    try:
        requests.post(url, data=payload)
    except Exception as e:
        print(f"خطأ في إرسال الرسالة: {e}")

def main(page: Page):
    # إرسال رسالة عند تشغيل التطبيق
    send_telegram_message("✅ تم تشغيل التطبيق")

    T = Text('Rakwan ali')
    page.add(T)
    page.update()

app(main)