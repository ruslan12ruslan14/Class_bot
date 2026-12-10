import telebot
import TELEGRAM_TOKEN
from schedule import schedule
from datetime import datetime, time
from zoneinfo import ZoneInfo

bot = telebot.TeleBot(TELEGRAM_TOKEN.token)


days = [
    "Понеділок",
    "Вівторок",
    "Середа",
    "Четвер",
    "П'ятниця",
    "Субота",
    "Неділя"
]


@bot.message_handler(commands=["start", "now"])
def current_lesson(message):
    now = datetime.now(ZoneInfo("Europe/Kyiv"))

    day = days[now.weekday()]
    current_time = now.time()

    lessons = schedule[day]

    if not lessons:
        bot.send_message(message.chat.id, "Сьогодні уроків немає!")
        return

    for number, lesson in lessons.items():

        start, end = lesson["time"].split("-")

        start = time.fromisoformat(start)
        end = time.fromisoformat(end)

        room = lesson["room"] or "Не вказано"

        if start <= current_time < end:
            bot.send_message(
                message.chat.id,
                f"📚 Зараз {number}-й урок\n"
                f"Предмет: {lesson['name']}\n"
                f"🚪 Кабінет: {room}\n"
                f"🕒 Час: {lesson['time']}"
            )
            return

        elif current_time < start:
            bot.send_message(
                message.chat.id,
                f"🔔 Зараз немає уроку\n\n"
                f"Наступний урок: {number}\n"
                f"📚 Предмет: {lesson['name']}\n"
                f"🚪 Кабінет: {room}\n"
                f"🕒 Час: {lesson['time']}"
            )
            return

    bot.send_message(message.chat.id, "✅ Усі уроки закінчилися!")


bot.infinity_polling()
