
import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes
)

TOKEN = os.environ["BOT_TOKEN"]
CHANNEL = "https://t.me/TON_CANAL"
CONTACT = "https://t.me/TON_PSEUDO"

def menu():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("💰 Nos informations", callback_data="infos")],
        [InlineKeyboardButton("❓ FAQ", callback_data="faq")],
        [InlineKeyboardButton("📢 Rejoindre notre canal", url=CHANNEL)],
        [InlineKeyboardButton("☎️ Contact", url=CONTACT)]
    ])

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "👋 BIENVENUE CHEZ LA SOURCE OFFICIEL 777\n\n"
        "Bienvenue sur notre bot officiel !\n\n"
        "Consulte nos informations, découvre notre FAQ "
        "ou rejoins notre canal Telegram.\n\n"
        "👇 Choisis une option :",
        reply_markup=menu()
    )

async def buttons(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if query.data == "infos":
        message = "💰 Retrouvez toutes nos informations sur notre canal officiel."

    elif query.data == "faq":
        message = (
            "❓ FAQ\n\n"
            "1. Comment rejoindre le canal ?\n"
            "Clique sur le bouton Rejoindre notre canal.\n\n"
            "2. Comment contacter le responsable ?\n"
            "Clique sur Contact.\n\n"
            "3. Comment utiliser le bot ?\n"
            "Utilise simplement les boutons du menu."
        )
    else:
        return

    await query.message.reply_text(message, reply_markup=menu())

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(buttons))
    print("Bot démarré !")
    app.run_polling()

if __name__ == "__main__":
    main()
