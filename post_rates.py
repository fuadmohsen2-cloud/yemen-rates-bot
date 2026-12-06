import json
import os
import requests

TOKEN = os.environ["BOT_TOKEN"]
CHANNEL = os.environ["CHANNEL_ID"]

def num(v):
    return f"{v:,}"

with open("rates.json", encoding="utf-8") as f:
    data = json.load(f)

s = data["markets"]["sanaa"]
a = data["markets"]["aden"]

# إزالة وسوم HTML مؤقتاً لاختبار الإرسال
text = (
    f"💵 أسعار الصرف — {data['date']}\n\n"
    f"🏙 صنعاء\n"
    f"🇺🇸 دولار: {num(s['USD'])}\n"
    f"🇸🇦 سعودي: {num(s['SAR'])}\n"
    f"🇦🇪 درهم: {num(s['AED'])}\n\n"
    f"🌊 عدن\n"
    f"🇺🇸 دولار: {num(a['USD'])}\n"
    f"🇸🇦 سعودي: {num(a['SAR'])}\n"
    f"🇦🇪 درهم: {num(a['AED'])}\n\n"
    f"⚠️ {data['note']}"
)

r = requests.post(
    f"https://api.telegram.org/bot{TOKEN}/sendMessage",
    json={"chat_id": CHANNEL, "text": text}, # تم حذف parse_mode
    timeout=30,
)

if not r.ok:
    print("🚨 خطأ من تيليجرام:", r.text)
else:
    print("✅ تم النشر بنجاح")
