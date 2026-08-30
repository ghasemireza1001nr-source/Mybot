import telebot
import os

TOKEN = os.environ.get("8993050012:AAFEBf2sI6dniomUI14yVjROvmFzqku88Hg")
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id, "سلام! ربات روی Render روشن شد 🚀")

print("ربات در حال اجراست...")
bot.infinity_polling()
