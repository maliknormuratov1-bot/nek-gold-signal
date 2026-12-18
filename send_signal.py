import os

import requests

TOKEN = os.environ["TELEGRAM_TOKEN"]

CHAT_ID = os.environ["CHAT_ID"]

message = (

    "🚀 NEK GOLD SIGNAL BOT\n\n"

    "✅ Telegram алоқаси ишлаяпти!\n"

    "📊 XAUUSD кузатув тизими тайёрланмоқда."

)

url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"

response = requests.post(

    url,

    json={"chat_id": CHAT_ID, "text": message},

    timeout=20

)

response.raise_for_status()

print("Telegram хабар юборилди!")
