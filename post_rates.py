import os
import requests

TOKEN = os.environ["BOT_TOKEN"]
CHANNEL = os.environ["CHANNEL_ID"]

r = requests.post(
    f"https://api.telegram.org/bot{TOKEN}/sendMessage",
    json={"chat_id": CHANNEL, "text": "تجربة إرسال من جيت هاب ✅"},
    timeout=30,
)

if not r.ok:
    print("🚨 خطأ من تيليجرام:", r.text)
else:
    print("✅ تم النشر بنجاح")
