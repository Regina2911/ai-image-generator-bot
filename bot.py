import telebot
from logic import *
from config import TOKEN
import os

bot = telebot.TeleBot(TOKEN)

user_state = {}
last_prompt = {}


# --- СТАРТ ---
@bot.message_handler(commands=['start'])
def handle_start(message):
    bot.send_message(
        message.chat.id,
        "Привет! 🤖 Я создаю картинки.\n\n"
        "📌 Команды:\n"
        "/gen — создать картинку\n"
        "/again — повторить последнюю\n"
        "/cancel — отмена\n"
        "/help — помощь"
    )


# --- ПОМОЩЬ ---
@bot.message_handler(commands=['help'])
def help_command(message):
    bot.send_message(
        message.chat.id,
        "Как пользоваться:\n\n"
        "1. Напиши /gen\n"
        "2. Введи описание картинки\n"
        "3. Получи результат 🎨"
    )


# --- НАЧАТЬ ГЕНЕРАЦИЮ ---
@bot.message_handler(commands=['gen'])
def gen_command(message):
    user_state[message.chat.id] = "waiting_prompt"
    bot.send_message(message.chat.id, "Напиши описание картинки ✍️")


# --- ПОВТОР ---
@bot.message_handler(commands=['again'])
def again_command(message):
    prompt = last_prompt.get(message.chat.id)

    if not prompt:
        bot.send_message(message.chat.id, "Нет прошлого запроса 🤔")
        return

    bot.send_chat_action(message.chat.id, 'typing')
    msg = bot.send_message(message.chat.id, "⏳ Генерирую снова...")

    status, image_path = generate_image(prompt)

    if status == "ok":
        with open(image_path, 'rb') as photo:
            bot.send_photo(message.chat.id, photo)

        bot.delete_message(message.chat.id, msg.message_id)
        os.remove(image_path)

    else:
        bot.send_message(message.chat.id, "Ошибка 😢")


# --- ОТМЕНА ---
@bot.message_handler(commands=['cancel'])
def cancel_command(message):
    user_state[message.chat.id] = None
    bot.send_message(message.chat.id, "Отменено 👍")


# --- ОБРАБОТКА ТЕКСТА ---
@bot.message_handler(func=lambda message: True)
def handle_message(message):

    if user_state.get(message.chat.id) != "waiting_prompt":
        bot.send_message(message.chat.id, "Напиши /gen чтобы создать картинку 🙂")
        return

    prompt = message.text
    user_state[message.chat.id] = None
    last_prompt[message.chat.id] = prompt

    # 👉 бот "печатает"
    bot.send_chat_action(message.chat.id, 'typing')

    # 👉 сообщение "генерирую"
    msg = bot.send_message(message.chat.id, "⏳ Генерирую картинку...")

    status, image_path = generate_image(prompt)

    if status == "ok":
        with open(image_path, 'rb') as photo:
            bot.send_photo(message.chat.id, photo)

        # 👉 удалить сообщение
        bot.delete_message(message.chat.id, msg.message_id)

        # 👉 удалить файл
        os.remove(image_path)

    elif status == "limit":
        bot.send_message(message.chat.id, "Сервис перегружен 😅 Попробуй позже")

    elif status == "bad_prompt":
        bot.send_message(message.chat.id, "Я не понял промт 🤔 Попробуй подробнее")

    else:
        bot.send_message(message.chat.id, "Ошибка сервера 😢")


bot.polling()