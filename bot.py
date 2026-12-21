import os
from telegram.ext import Application, ChatJoinRequestHandler

TOKEN = os.environ["9088487895:AAH-nDBcNzSV-uX-p6QfrM6DCgklU0NvihE"]

async def approve(update, context):
    await update.chat_join_request.approve()

app = Application.builder().token(TOKEN).build()
app.add_handler(ChatJoinRequestHandler(approve))
app.run_polling(allowed_updates=["chat_join_request"])
