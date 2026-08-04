bot.py

import os
import telebot
from flask import Flask
from threading import Thread

BOT_TOKEN = os.getenv('BOT_TOKEN')
GROUP_ID = int(os.getenv('GROUP_ID'))

bot = telebot.TeleBot(BOT_TOKEN)
app = Flask(__name__)

@app.route('/')
def home():
    return 'Bot is running'

@bot.message_handler(func=lambda m: True)
def forward_message(message):
    try:
        bot.forward_message(GROUP_ID, message.chat.id, message.message_id)
        bot.reply_to(message, '✅ পাঠানো হয়েছে')
    except Exception as e:
        print(e)

def run_bot():
    bot.infinity_polling(skip_pending=True)

Thread(target=run_bot).start()

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 10000)))