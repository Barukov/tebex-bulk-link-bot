import os
from telegram import Update
from telegram.ext import Updater, CommandHandler, CallbackContext

TOKEN = os.getenv("TELEGRAM_TOKEN")
ADMIN_IDS = [int(x) for x in os.getenv("ADMIN_IDS", "").split(",") if x]

def start(update: Update, context: CallbackContext):
    update.message.reply_text("Бот работает 👍")

def links(update: Update, context: CallbackContext):
    if update.effective_user.id not in ADMIN_IDS:
        return

    if len(context.args) < 2:
        update.message.reply_text("Используй: /links <кол-во> <цена>")
        return

    count = int(context.args[0])
    price = context.args[1]

    links = []
    for i in range(count):
        links.append(f"https://pay.tebex.io/example-link-{i}-{price}")

    update.message.reply_text("\n".join(links))

def main():
    updater = Updater(TOKEN, use_context=True)
    dp = updater.dispatcher

    dp.add_handler(CommandHandler("start", start))
    dp.add_handler(CommandHandler("links", links))

    updater.start_polling()
    updater.idle()

if __name__ == "__main__":
    main()
