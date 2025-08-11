from telegram.ext import Updater, CommandHandler, MessageHandler, Filters
from config import TOKEN
from registr import start_handler, language_handler, registration_steps, contact_handler

updater = Updater(TOKEN)
dp = updater.dispatcher

dp.add_handler(CommandHandler("start", start_handler))

dp.add_handler(MessageHandler(Filters.regex("^(🇺🇿 O'zbekcha|🇬🇧 English)$"), language_handler))

dp.add_handler(MessageHandler(Filters.contact, contact_handler))

dp.add_handler(MessageHandler(Filters.text & ~Filters.command, registration_steps))

updater.start_polling()
updater.idle()
