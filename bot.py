from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, ContextTypes, CallbackQueryHandler

TOKEN = "8395752191:AAEt79cTiC0O4FmzXs1_8MTNlyU_fm3oGO0"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("✨ Начать заниматься", callback_data='start_practice')],
        [InlineKeyboardButton("ℹ️ О боте", callback_data='about')]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await update.message.reply_text(
        "👋 Здравствуйте! Я — логопедический помощник.\n"
        "Готовы начать развивать речь вашего ребёнка?",
        reply_markup=reply_markup
    )

async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    
    if query.data == 'about':
        await query.edit_message_text(
            "🤖 Бот для развития речи детей 3-9 лет.\n"
            "Создан логопедом-дефектологом для ежедневных коротких занятий."
        )

def main():
    application = Application.builder().token(TOKEN).build()
    
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CallbackQueryHandler(button_handler))
    
    print("✅ Бот запущен!")
    application.run_polling()

if __name__ == "__main__":
    main()