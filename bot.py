import os

from dotenv import load_dotenv
from telebot import TeleBot
from llm import MyLLM
from db import Db

load_dotenv()

ai_token = os.environ.get("AI_KEY")
tg_token = os.environ.get("TG_TOKEN")

bot = TeleBot(tg_token)

llms = {}

@bot.message_handler()
def user_message(message):
    db = Db()

    user_id = message.from_user.id
    if user_id not in llms:
        initial_messages = db.list_message(user_id)
        llms[user_id] = MyLLM(
            ai_token, 
            "https://gptunnel.ru/v1/chat/completions",
            initial_messages=initial_messages,
        )

    llm = llms[user_id]

    db.add_message(
        message.text,
        "user",
        user_id,
    )
    for response in llm.send_message(message.text):
        db.add_message(
            response,
            "assistant",
            user_id,
        )

    bot.send_message(
        message.chat.id,
        response,
    )     
        

bot.infinity_polling()