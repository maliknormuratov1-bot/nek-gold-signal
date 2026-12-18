

import os

import requests

from telegram import Update

from telegram.ext import Application, CommandHandler, ContextTypes

TOKEN = os.getenv("TELEGRAM_TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):

    await update.message.reply_text(

        "🚀 NEK GOLD SIGNAL BOT ишга тушди!\n\n"

        "XAUUSD сигналлари тез орада!"

    )

async def status(update: Update, context: ContextTypes.DEFAULT_TYPE):

    await update.message.reply_text(

        "✅ Бот ишлаяпти.\n"

        "📊 XAUUSD кузатув режими."

    )

def main():

    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))

    app.add_handler(CommandHandler("status", status))

    app.run_polling()

if __name__ == "__main__":

    main()
