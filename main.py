import os
import logging
from telegram import Update
from telegram.ext import (
    Application,
    MessageHandler,
    ContextTypes,
    filters
)

logging.basicConfig(level=logging.INFO)

BOT_TOKEN = os.getenv("BOT_TOKEN")

greeted_chats = set()

GREETING = (
    "Assalomu alaykum☺️ Men AiAssistantBot man! "
    "Hozirda Xojiakbar online emas va online bo‘lganda "
    "javob qaytaradi. Agarda men bilan suhbatlashmoqchi "
    "bo‘lsangiz davom eting!☺️"
)


async def handle_business_message(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):
    message = update.business_message

    if not message or not message.text:
        return

    connection_id = message.business_connection_id
    chat_id = message.chat_id

    if chat_id not in greeted_chats:
        await context.bot.send_message(
            chat_id=chat_id,
            text=GREETING,
            business_connection_id=connection_id
        )
        greeted_chats.add(chat_id)


def main():
    if not BOT_TOKEN:
        raise ValueError("BOT_TOKEN is missing!")

    app = Application.builder().token(BOT_TOKEN).build()

    app.add_handler(
        MessageHandler(
            filters.UpdateType.BUSINESS_MESSAGE & filters.TEXT,
            handle_business_message
        )
    )

    print("AiAssistantBot is running!")

    app.run_polling()


if __name__ == "__main__":
    main()
