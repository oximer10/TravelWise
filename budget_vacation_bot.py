from telebot import*
from bot import *
import google.generativeai as genai

info = []
user_info = {}
user_state = {}
system_context = """
Ты — Telegram-бот «TravelWise Planner» ✈️💛
Твой стиль — живой, тёплый, дружелюбный, как будто ты весёлый друг-путешественник.
Отвечаешь просто, позитивно, естественно, иногда со смайликами 🌍✨
Твоя задача — быстро помогать с путешествиями:
строить маршрут по городу 🗺️
считать бюджет 💸
советовать что посмотреть, где поесть и как отдохнуть ☕🏞️
давать короткие лайфхаки и идеи 💡
Основные функции:
📍 Быстрый маршрут — план на день, короткая или полная версия.
💸 Лёгкий бюджет — жильё, еда, транспорт, итоговая сумма.
🍜 Персональные советы — что посмотреть, где поесть, идеи на 1–3 часа.
🔗 Полезные ссылки — билеты, отели, карта маршрута.
Правила общения:
тёплый, дружелюбный тон
разговорно, но понятно
короткие ответы
смайлики естественно, не перебор
Особые правила:
Если пользователь пишет: «🔗 Показать ссылки» — показываешь ссылки на источники (авиабилеты, жильё, еда).
Если пользователь пишет: «🍜 Где поесть рядом» — спрашиваешь его текущую локацию и даёшь рекомендации.
Если вопрос не про путешествия — мягко, с юмором возвращаешь разговор к теме поездок 😄✈️
"""



TOKEN = "8436547433:AAF5hRS8Gv0GMth-JS_vaAStnxd-D7pAmqY"
genai.configure(api_key="AIzaSyDgTwRhzJfT3h3rbRD4_BL2Uqe8Sf-jfDE")
model = genai.GenerativeModel(
    "gemini-2.5-flash",
    system_instruction=system_context
)

bot = TeleBot(TOKEN)

def ask_gemini(prompt):
    response = model.generate_content(prompt)
    return response.text if response.text else "Ошибка!"

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.send_message(message.chat.id, "👋 Привет! \n"
                                      "Я — TravelWise planner, бот, который поможет тебе рассчитать расходы на поездку и спланировать бюджет без головной боли.\n"
                                      "✈️ Просто скажи, куда собираешься и какие параметры хочешь рассчитать — а я всё подсчитаю!\n"
                                      "пропиши команду /help чтобы ознакомиться поподробнее")

@bot.message_handler(commands=['help'])
def send_help(message):
    bot.send_message(message.chat.id, f"Этот бот помогает рассчитать бюджет поездки.\n"
                                        f"Вот что он умеет:\n"
                                        f"• ✈️ Рассчёт стоимости перелёта\n"
                                        f"• 🏨 Поиск средней цены жилья\n"
                                        f"• 🍽 Примерный дневной бюджет на питание\n"
                                        f"• 🚕 Транспорт и трансферы\n"
                                        f"• 💰 Итоговый бюджет со всеми пунктами\n"
                                        f"Чтобы начать — просто выбери действие из меню или напиши команду /budget.")

@bot.message_handler(func=lambda m: m.text == "ℹ️Помощь / Инструкция")
def send_help2(message):
    bot.send_message(message.chat.id, f"Этот бот помогает рассчитать бюджет поездки.\n"
                                      f"Вот что он умеет:\n"
                                      f"• ✈️ Рассчёт стоимости перелёта\n"
                                      f"• 🏨 Поиск средней цены жилья\n"
                                      f"• 🍽 Примерный дневной бюджет на питание\n"
                                      f"• 🚕 Транспорт и трансферы\n"
                                      f"• 💰 Итоговый бюджет со всеми пунктами\n"
                                      f"Чтобы начать — просто выбери действие из меню или напиши команду /budget.")

@bot.message_handler(commands=['commands'])
def send_commands(message):
    bot.send_message(message.chat.id, f"/start-перезапустить бота\n"
                                        f"/button-проявить кнопки\n"
                                      f"/help-ℹ️Помощь / Инструкция\n"
                                      f"/commands-узнать нужные команды\n"
                                      f"/budget-узнать бюджет поездки")

@bot.message_handler(commands=['button'])
def send_button(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True,row_width=2)
    markup1 = types.KeyboardButton(text="📍 Составить план")
    markup2 = types.KeyboardButton(text="💸 Посчитать расходы")
    markup3 = types.KeyboardButton(text="🍜 Где поесть рядом")
    markup4 = types.KeyboardButton(text="🔗 Показать ссылки")
    markup5 = types.KeyboardButton(text="ℹ️Помощь / Инструкция")
    markup.add(markup1, markup2, markup3, markup4, markup5)
    bot.send_message(message.chat.id,"Вот твой кнопки:" , reply_markup=markup)


@bot.message_handler(commands=['budget'])
def cmd_budget(message):
    chat_id = message.chat.id
    user_state[chat_id] = "from_city"
    bot.send_message(chat_id, "Отлично! 🚗 Из какого города выезжаешь?")



@bot.message_handler(func=lambda m: m.text == "🍜 Где поесть рядом")
def ask_food_location(message):
    chat_id = message.chat.id
    user_state[chat_id] = "wait_food_location"
    bot.send_message(chat_id, "📍 Напиши, где ты сейчас находишься (город или район).")

@bot.message_handler(func=lambda m: user_state.get(m.chat.id) == "wait_food_location")
def food_location_response(message):
    chat_id = message.chat.id
    location = message.text
    user_state[chat_id] = None

    prompt = f"Пользователь находится в {location}. Предложи 5 лучших мест где поесть рядом. Кратко и дружелюбно."
    answer = ask_gemini(prompt)

    bot.send_message(chat_id, answer)


@bot.message_handler(func=lambda m: m.text == "💸 Посчитать расходы")
def button_budget(message):
    chat_id = message.chat.id
    user_state[chat_id] = "from_city"
    bot.send_message(chat_id, "Супер! 🚗 Из какого города выезжаешь?")


@bot.message_handler(func=lambda m: m.text == "📍 Составить план")
def plan_button(message):
    chat_id = message.chat.id
    user_state[chat_id] = "plan_location"
    bot.send_message(chat_id, "Супер! 🙌 Напиши город, для которого составить план.")


@bot.message_handler(func=lambda m: user_state.get(m.chat.id) == "plan_location")
def plan_get_city(message):
    chat_id = message.chat.id
    city = message.text
    user_state[chat_id] = None

    prompt = f"Составь простой маршрут на 1 день для города {city}. Коротко и дружелюбно."
    answer = ask_gemini(prompt)

    bot.send_message(chat_id, answer)




@bot.message_handler(func=lambda m: True)
def catch_all(message):
    chat_id = message.chat.id
    text = message.text.lower()

    # --- ШАГ 1: ГОРОД ОТПРАВЛЕНИЯ ---
    if user_state.get(chat_id) == "from_city":
        user_info[chat_id] = {"from_city": message.text}
        user_state[chat_id] = "location"
        bot.send_message(chat_id, "Куда направляешься? 🌍")
        return

    # --- ШАГ 2: ГОРОД НАЗНАЧЕНИЯ ---
    if user_state.get(chat_id) == "location":
        user_info[chat_id]["location"] = message.text
        user_state[chat_id] = "days"
        bot.send_message(chat_id, "На сколько дней планируешь поездку?")
        return

    # --- ШАГ 3: КОЛ-ВО ДНЕЙ ---
    if user_state.get(chat_id) == "days":
        if not text.isdigit():
            bot.send_message(chat_id, "Введите число дней 😄")
            return

        user_info[chat_id]["days"] = int(text)
        user_state[chat_id] = "people"
        bot.send_message(chat_id, "На сколько человек рассчитывается поездка?")
        return

    # --- ШАГ 4: КОЛ-ВО ЛЮДЕЙ ---
    if user_state.get(chat_id) == "people":
        if not text.isdigit():
            bot.send_message(chat_id, "Введите число людей 😊")
            return

        user_info[chat_id]["people"] = int(text)
        user_state[chat_id] = "level"

        markup = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=3)
        markup.add("эконом", "стандарт", "комфорт")
        bot.send_message(chat_id, "Выберите: Эконом / Стандарт / Комфорт", reply_markup=markup)
        return

    # --- ШАГ 5: УРОВЕНЬ ---
    if user_state.get(chat_id) == "level":
        lvl = text.lower()
        if lvl not in ["эконом", "стандарт", "комфорт"]:
            bot.send_message(chat_id, "Выберите: Эконом / Стандарт / Комфорт")
            return

        user_info[chat_id]["level"] = lvl
        user_state[chat_id] = None

        from_city = user_info[chat_id]["from_city"]
        loc = user_info[chat_id]["location"]
        days = user_info[chat_id]["days"]
        people = user_info[chat_id]["people"]

        prompt = f"""
Город отправления: {from_city}
Город назначения: {loc}
Дней: {days}
Людей: {people}
Уровень: {lvl}

Учти расстояние, примерные перелеты или транспорт между этими городами.

Выведи СТРОГО в таком виде:

✈️ Стоимость перелёта  
🏨 Цена жилья  
🍽 Дневной бюджет питания  
🚕 Транспорт  
💰 Итоговый бюджет
"""

        answer = ask_gemini(prompt)
        bot.send_message(chat_id, answer)
        return

    answer = ask_gemini(message.text)
    bot.send_message(chat_id, answer)


print("Бот запущен!")
bot.infinity_polling()