from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import Application, CommandHandler, ContextTypes

TOKEN = "8395752191:AAEt79cTiC0O4FmzXs1_8MTNlyU_fm3oGO0"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Обработка команды /start с поддержкой параметра из канала"""
    # Если пользователь пришёл из канала (ссылка ?start=channel)
    if context.args and context.args[0] == "channel":
        await update.message.reply_text(
            "🌟 Добро пожаловать из канала «Мама, я говорю»!\n\n"
            "Начнём бесплатную неделю «5 минут в день» для развития речи?\n"
            "Каждый день — короткое задание, которое ребёнок выполнит с удовольствием!",
            reply_markup=ReplyKeyboardMarkup(
                [["👉 Начать заниматься"]],
                resize_keyboard=True,
                one_time_keyboard=True
            )
        )
    else:
        # Обычное приветствие для других пользователей
        await update.message.reply_text(
            "👋 Здравствуйте! Я — логопедический помощник.\n"
            "Готовы начать развивать речь вашего ребёнка?",
            reply_markup=ReplyKeyboardMarkup(
                [["📚 Перейти к заданиям 🎯"], ["ℹ️ О боте ℹ️"]],
                resize_keyboard=True
            )
        )

def main():
    application = Application.builder().token(TOKEN).build()
    
    application.add_handler(CommandHandler("start", start))
    
    print("✅ Бот запущен!")
    application.run_polling()

if __name__ == "__main__":
    main()