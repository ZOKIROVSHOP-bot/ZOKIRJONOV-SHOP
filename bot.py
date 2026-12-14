
import os
from telegram import Update
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters
)

BOT_TOKEN = os.getenv("BOT_TOKEN")
ADMIN_ID = 8671773441

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🛍 ZOKIROV SHOP ga xush kelibsiz!\n\n"
        "Buyurtmangizni shu yerga yozing."
    )

async def order(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    message = update.message.text

    await context.bot.send_message(
        chat_id=ADMIN_ID,
        text=f"🛒 YANGI BUYURTMA\n\n"
             f"👤 Ism: {user.full_name}\n"
             f"🆔 ID: {user.id}\n"
             f"📦 Buyurtma: {message}"
    )

    await update.message.reply_text(
        "✅ Buyurtmangiz qabul qilindi!\n"
        "Tez orada siz bilan bog‘lanamiz."
    )

def main():
    if not BOT_TOKEN:
        raise ValueError("BOT_TOKEN sozlanmagan!")

    app = ApplicationBuilder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, order))
    app.run_polling()

if __name__ == "__main__":
    main()
                
