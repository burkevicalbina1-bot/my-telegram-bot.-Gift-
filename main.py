import telebot
import random
import time
from collections import defaultdict

TOKEN = "8891451519:AAFBJBxqXjeYUZECceLSg2QBvxhHY6WSrBM"
GIFT_PHOTO = "https://ibb.co/kgkKJdDQ"

bot = telebot.TeleBot(TOKEN)

# Статистика активности
message_count = defaultdict(int)      # сколько сообщений написал
last_win_time = defaultdict(float)    # когда последний раз выиграл
COOLDOWN_MINUTES = 15

# ==================== ХЕНДЛЕР ====================
@bot.message_handler(content_types=['text'])
def handle_message(message):
    if message.chat.type == 'private':
        if message.text.lower() in ['/start', 'start']:
            bot.send_message(message.chat.id, "👤 Юз мой  — @tantitver")
        return

    # Группа
    user_id = message.from_user.id
    message_count[user_id] += 1   # Увеличиваем счётчик сообщений

    current_time = time.time()

    # Шанс на подарок (учитываем активность)
    if current_time - last_win_time[user_id] > COOLDOWN_MINUTES * 60:  # кулдаун
        # Чем больше написал — тем выше шанс
        activity = message_count[user_id]
        chance = min(15, 5 + activity // 3)   # от 5% до 15%

        if random.randint(1, 100) <= chance:
            give_gift(message.chat.id, user_id)

# ===================== ПОДАРОК =====================
def give_gift(chat_id, winner_id):
    last_win_time[winner_id] = time.time()
    
    winner = "участник"
    if winner_id in message_count:
        winner = "активный участник"

    text = f"""🎉 Поздравляю!
🎁 Ты выиграл Мишка 🧸 от @tantitver
✅ Подарок отправлен.

🌟 Купить звезды дешево с любым способом оплаты: @lsstarzbot

🚨 пишите сообщения в чате, и получайте возможность так же залутать подарки

🎀 так же мы можете выбить мишку у @aftter в его чате - @chatikloxssy"""

    try:
        bot.send_photo(chat_id, GIFT_PHOTO, caption=text, parse_mode='HTML')
    except:
        bot.send_message(chat_id, text)

# ===================== ЗАПУСК =====================
print("🎁 Бот запущен и готов работать!")

while True:
    try:
        bot.infinity_polling(none_stop=True, interval=1, timeout=20)
    except Exception as e:
        print(f"⚠️ Ошибка: {e}")
        print("🔄 Перезапуск через 10 секунд...")
        time.sleep(10)
