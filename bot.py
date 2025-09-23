import os
from dotenv import load_dotenv
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
from controller import Controller  # Импортируем ваш класс Controller

# Загружаем переменные из .env файла
load_dotenv()

class Bot:
    def __init__(self):
        self.token = os.getenv('BOT_TOKEN')  # Берем токен из переменных окружения
        
        if not self.token:
            raise ValueError("BOT_TOKEN не найден в .env файле!")
        
        self.controller = Controller()  # Используем ваш Controller
        self.app = Application.builder().token(self.token).build()
        
        # Регистрируем обработчики
        self.app.add_handler(CommandHandler("start", self.start_handler))
        self.app.add_handler(CommandHandler("stats", self.stats_handler))
        self.app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, self.echo_handler))

    async def start_handler(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Обработчик команды /start"""
        await update.message.reply_text("Привет! Я эхо-бот. Отправь мне любое сообщение, и я буду считать обращения. Используй /stats для статистики.")

    async def stats_handler(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Обработчик команды /stats"""
        stats = self.controller.get_stats()
        await update.message.reply_text(stats)

    async def echo_handler(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Обработчик текстовых сообщений"""
        user_message = update.message.text
        response = self.controller.process_message(user_message)
        await update.message.reply_text(response)

    def run(self):
        """Запускает бота"""
        print("Бот запущен...")
        self.app.run_polling()

# Добавьте это, чтобы можно было запускать бота напрямую
if __name__ == "__main__":
    bot = Bot()
    bot.run()