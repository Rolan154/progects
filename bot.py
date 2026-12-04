from config import token
import telebot
from random import choice

bot = telebot.TeleBot(token)

@bot.message_handler(commands=['help', 'start'])
def send_welcome(message):
    bot.reply_to(message, """\
Hi there, I am EchoBot.
I am here to echo your kind words back to you. Just say anything nice and I'll say the exact same thing to you!\
""")


@bot.message_handler(commands=['info'])
def info_message(message):
    bot.reply_to(message, """\
Привет, я EchoBot, который умеет отвечать на команды help, start. Также я умею принимать и обрабатывать любой текст\
""")

@bot.message_handler(commands=['quote'])
def quote_message(message):
    quote = choice(["Сложнее всего начать действовать, все остальное зависит только от упорства", "Неудача — это возможность начать заново, но уже более мудро", "Начинать всегда стоит с того, что сеет сомнения"])
    bot.reply_to(message, quote)


# Handle all other messages with content_type 'text' (content_types defaults to ['text'])
@bot.message_handler(func=lambda message: True)
def echo_message(message):
    bot.reply_to(message, message.text)


bot.infinity_polling()