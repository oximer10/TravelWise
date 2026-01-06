# blog
# 🌍 TravelWise Planner — Telegram Bot

**Учебный / практический проект: Telegram-бот для планирования путешествий**  

---

## 🧑‍💻 Обо мне
- Разработчик: Мерхат  
- Язык: Python  
- Тип проекта: учебный Telegram-бот  

---

## 🤖 О боте
TravelWise Planner помогает пользователям **планировать путешествия**:  
- Просмотр маршрутов  
- Расчет бюджета поездки  
- Советы по достопримечательностям  
- Интерактивные кнопки для удобного использования  

Проект создан для практики работы с Python, Telegram API и базами данных.

---

## 🛠 Технологии
- Язык: Python  
- Библиотеки: `python-telegram-bot`, `requests`, `pandas`, `python-decouple`
- Инструменты: PyCharm / VS Code, Git & GitHub  ,GeminiAPI

---

## 📂 Структура проекта
travelwise-bot/
├── bot.py # Главный файл с логикой бота
├── handlers/ # Файлы с обработчиками команд
├── data/ # Файлы базы данных и ресурсы
├── requirements.txt # Зависимости проекта
└── README.md # Этот файл

yaml
Копировать код

---

## 🚀 Как запустить
1. Клонируйте репозиторий:
```bash
git clone https://github.com/username/travelwise-bot.git
cd travelwise-bot
Установите зависимости:

bash
Копировать код
pip install -r requirements.txt
Создайте .env файл с токеном бота:

ini
Копировать код
TELEGRAM_TOKEN=ваш_токен
Запустите бота:

bash
Копировать код
python bot.py
Откройте Telegram и найдите бота по имени: @@budget_vacationbot

