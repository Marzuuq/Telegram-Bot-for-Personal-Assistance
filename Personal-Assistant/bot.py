import os;
from dotenv import load_dotenv
from telegram.ext import Application
from telegram import Update
from telegram.ext import CommandHandler, ContextTypes


load_dotenv()
BOT_TOKEN = os.getenv("BOT_TOKEN")
application = Application.builder().token(BOT_TOKEN).build()

async def start (update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Hey Marzooq! Your Bot is alive and actively listening 👀" )

application.add_handler(CommandHandler("start" , start))
application.run_polling(close_loop=False)