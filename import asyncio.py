import telebot
from telebot import types

TOKEN = '8559373272:AAFMnjy5iZX4qSyzrffdwoXra2Ba8KssyU0'

bot = telebot.TeleBot(TOKEN)

user_data = {}

def get_inline_keyboard():
    markup = types.InlineKeyboardMarkup()
    # callback_data — это то, что бот «услышит» при нажатии
    btn = types.InlineKeyboardButton(text="Нажми меня! 👆", callback_data="add")
    markup.add(btn)
    return markup

@bot.message_handler(commands=['start'])
def start_handler(message):
    user_id = message.from_user.id
    if user_id not in user_data:
        user_data[user_id] = 0
    
    bot.send_message(
        message.chat.id, 
        "Привет! Я бот-счётчик. Нажимай на кнопку, чтобы считать:",
        reply_markup=get_inline_keyboard()
    )

@bot.message_handler(commands=['count'])
def count_handler(message):
    count = user_data.get(message.from_user.id, 0)
    bot.send_message(message.chat.id, f"Текущий счёт: **{count}**", parse_mode="Markdown")

@bot.message_handler(commands=['reset'])
def reset_handler(message):
    user_data[message.from_user.id] = 0
    bot.send_message(message.chat.id, "Счётчик обнулен. Начинаем заново!")

@bot.callback_query_handler(func=lambda call: call.data == "add")
def callback_inline(call):
    user_id = call.from_user.id

    user_data[user_id] = user_data.get(user_id, 0) + 1
    new_count = user_data[user_id]

    try:
        bot.edit_message_text(
            chat_id=call.message.chat.id,
            message_id=call.message.message_id,
            text=f"Вы нажали кнопку {new_count} раз(а)!",
            reply_markup=get_inline_keyboard()
        )
    except Exception as e:
        print(f"Ошибка при обновлении: {e}")

    bot.answer_callback_query(call.id)

if __name__ == '__main__':
    print("Бот запущен...")
    bot.infinity_polling()