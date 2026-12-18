import telebot
import os
import sqlite3

token = "9114231892:AAHEtaaH8f3Y4zGuv3lL7o7LpH15owU32ZI" 
bot = telebot.TeleBot(token)

@bot.message_handler(commands=['start'])
def on_start(message):
    bot.send_message(message.chat.id, "Привет! Ты тут пришёл для того, чтобы у тебя была работа в KFC, да? Ну тогда напиши о себе!")

print("Бот запущен. Открой Telegram и отправь /start")


@bot.message_handler(commands=['help'])
def on_help(message):
    bot.send_message(message.chat.id, "Команда start вы можете написать свою заявку на работником кфс, Команда help помагает какие команды вообще есть(доступны гланым админам),Комнада delete удаляет содрутников кфс(вы можете сделать человеку или лучше,или хуже),Команда Add она добавляет содрутников кфс(тоже самое как и с delete только на противоположную сторону)")
    
    
@bot.message_handler(commands=['delete'])
def delete_message(message):
    chat_id = message.chat.id
    if message.reply_to_message is None:
        return bot.reply_to(message, "")
    
@bot.message_handler(content_types=["text"])
def on_text(message):
    bot.send_message(message.chat.id, f"Ты написал: {message.text} Анкета принята ожидайте! Ваша Анкета Работника КФС принята! Поздравляю теперь ВЫ участник КФС!!!!")
@bot.message_handler(commands=['add'])

def add(message):
    bot.reply_to(message, "Какого Работника КФС вы хотите добавить??")
    bot.register_next_step_handler(message, save_task)

print("1) Файлы в папке data:")
if os.path.isdir("data"):
    print("   ", os.listdir("data"))
else:
    print("    папки data нет!")

print("\n2) Содержимое data/clients.txt:")
path = "data/clients.txt"
if os.path.exists(path):
    with open(path, "r", encoding="utf-8", errors="replace") as f:
        text = f.read()


bot.infinity_polling()