import telebot

# تم إدراج التوكن الخاص بك هنا
TOKEN = '8630779942:AAHJnERRYG_xS_-RkhUCVevpysr2DaSSf7A'
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "أهلاً بك في بوت فينوم! أنا جاهز للعمل.")

@bot.message_handler(func=lambda message: True)
def echo_all(message):
    bot.reply_to(message, message.text)

bot.infinity_polling()
