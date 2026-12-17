
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes
import pycountry

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "أهلاً بك في بوت الدول 🌍\n"
        "اكتب /countries لعرض جميع الدول."
    )

def get_flag(code):
    return ''.join(chr(127397 + ord(c)) for c in code)

countries_list = [
    f"{get_flag(c.alpha_2)} {c.name}"
    for c in pycountry.countries
]

async def countries(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🌍 قائمة دول العالم:\n\n" + "\n".join(countries_list)
    )

import os

app = Application.builder().token(os.getenv("BOT_TOKEN")).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("countries", countries))

print("البوت يعمل الآن...")
app.run_polling()
