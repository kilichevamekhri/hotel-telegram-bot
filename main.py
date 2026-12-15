import os
import telebot

TOKEN = os.getenv("BOT_TOKEN")

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(
        message,
        "Assalomu alaykum! 🏨\n"
        "Hotel Booking botimizga xush kelibsiz!\n\n"
        "Mehmonxona xizmatlaridan foydalanishingiz mumkin."
    )

bot.infinity_polling()
