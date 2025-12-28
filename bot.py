import os
import telebot
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

TOKEN = os.environ.get('BOT_TOKEN')
if not TOKEN:
    logger.error("❌ BOT_TOKEN не найден! Добавьте в Environment Variables Render")
    exit(1)

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    logger.info(f"Start от {message.from_user.id}")
    bot.send_message(message.chat.id, '✅ Бот работает на Render!')

@bot.message_handler(func=lambda message: True)
def echo(message):
    bot.reply_to(message, f"Вы: {message.text}")

if __name__ == '__main__':
    logger.info("🚀 Запуск бота...")
    bot.polling(none_stop=True, interval=0, timeout=60)
