import telebot

TOKEN = "ОСЫНДА_ТОКЕН_БОЛАДЫ"
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id, "Салем! Бот жұмыс істеп тұр ✅")

@bot.message_handler(func=lambda m: True)
def echo(message):
    bot.send_message(message.chat.id, "Сен жаздың: " + message.text)

bot.polling()
