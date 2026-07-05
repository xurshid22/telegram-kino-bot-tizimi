# Professional Telegram Kino Bot

A high-performance, robust, and secure Telegram Movie Bot built with **Python 3.14**, **aiogram v3 (Asyncio)**, and **SQLite (aiosqlite)**.

---

## 🌐 Tillar / Языки / Languages
- [🇺🇿 O'zbekcha](#-ozbekcha)
- [🇷🇺 Русский](#-русский)
- [🇬🇧 English](#-english)

---

## 🇺🇿 O'zbekcha

### 📝 Loyiha Haqida
Ushbu bot foydalanuvchilarga kino kodlari orqali videolarni qidirish va tomosha qilish imkonini beradi. Kanallar va guruhlar egalari uchun o'z auditoriyalarini oshirish maqsadida majburiy a'zolik tizimi integratsiya qilingan. Loyiha to'liq asinxron arxitekturaga ega va Python 3.14.4 talablariga to'liq javob beradi.

### ✨ Imkoniyatlari
* **🎬 Kino kodli qidiruv:** Foydalanuvchilar faqat kino kodini yuborish orqali kerakli videoni tezkorlik bilan qabul qilishadi.
* **🔗 Majburiy obuna (Sponsor check):** Botdan foydalanishdan oldin, foydalanuvchilar ma'lumotlar bazasida ko'rsatilgan homiy kanallarga a'zo bo'lishlari shart.
* **🛡️ Ikki bosqichli adminlik huquqi:**
  * **Super Admin (.env):** Bot egalari, ular qo'shimcha adminlarni qo'shish va o'chirish huquqiga ega.
  * **Database Admin (Baza):** Super Admin tomonidan tayinlangan, kinolar va homiy kanallarni boshqara oladigan yordamchilar.
* **📊 Kengaytirilgan statistika:** Foydalanuvchilar, bloklanganlar va kinolarning umumiy sonini ko'rish.
* **📢 Reklama tarqatish (Broadcast):** Barcha foydalanuvchilarga xabarlarni xavfsiz va Telegram limitlariga muvofiq ravishda (kichik kechikishlar bilan) nusxalab yuborish.
* **💾 Asinxron SQLite bazasi:** Python 3.14 da oqimlar (threading) bilan yuzaga keladigan muammolarni bartaraf etuvchi asinxron ulanish tizimi.

### 🛠️ Texnologiyalar
* **Dasturlash tili:** Python 3.14+
* **Kutubxona:** aiogram v3 (Telegram Bot API wrapper)
* **Ma'lumotlar bazasi:** SQLite + aiosqlite (Async context manager)
* **Sozlamalar:** python-dotenv, pydantic-settings

### 🚀 O'rnatish va Sozlash

1. **Repozitoriyani yuklab oling:**
   ```bash
   git clone https://github.com/xurshid22/telegram-kino-bot-tizimi.git
   cd telegram-kino-bot-tizimi/telegram_bot
   ```

2. **Virtual muhitni yarating va faolllang:**
   ```bash
   python -m venv venv
   # Windows uchun:
   .\venv\Scripts\activate
   # Linux/macOS uchun:
   source venv/bin/activate
   ```

3. **Kutubxonalarni o'rnating:**
   ```bash
   pip install -r requirements.txt
   ```

4. **`.env` faylini sozlang:**
   `telegram_bot` papkasi ichida `.env` faylini yarating va quyidagi ma'lumotlarni kiriting:
   ```env
   BOT_TOKEN=Sizning_Bot_Tokeningiz
   ADMINS=Sizning_Telegram_IDingiz
   DB_PATH=movies_bot.db
   ```

5. **Botni ishga tushiring:**
   ```bash
   python main.py
   ```

---

## 🇷🇺 Русский

### 📝 О проекте
Этот Telegram-бот позволяет пользователям находить и смотреть фильмы по специальным цифровым кодам. Для владельцев каналов и групп интегрирована система обязательной подписки, помогающая эффективно увеличивать аудиторию. Проект построен на полностью асинхронной архитектуре и оптимизирован под Python 3.14.4.

### ✨ Возможности
* **🎬 Поиск фильмов по кодам:** Быстрый поиск и отправка видео по числовому коду.
* **🔗 Обязательная подписка:** Проверка подписки пользователя на спонсорские каналы перед доступом к контенту.
* **🛡️ Двухуровневая система администраторов:**
  * **Super Admin (.env):** Создатель бота, управляющий списком других администраторов.
  * **Database Admin (БД):** Помощники, назначенные владельцем, с правами на управление фильмами и каналами.
* **📊 Статистика:** Просмотр общего числа пользователей, заблокированных и фильмов.
* **📢 Рассылка рекламы:** Отправка сообщений всем пользователям с соблюдением лимитов Telegram.
* **💾 Асинхронная база SQLite:** Решена проблема с перезапуском потоков в Python 3.14 с помощью безопасного async-контекста.

### 🚀 Установка и настройка

1. **Клонируйте репозиторий:**
   ```bash
   git clone https://github.com/xurshid22/telegram-kino-bot-tizimi.git
   cd telegram-kino-bot-tizimi/telegram_bot
   ```

2. **Настройте виртуальное окружение:**
   ```bash
   python -m venv venv
   # Windows:
   .\venv\Scripts\activate
   # Linux/macOS:
   source venv/bin/activate
   ```

3. **Установите зависимости:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Создайте файл `.env`:**
   Внутри папки `telegram_bot` создайте `.env`:
   ```env
   BOT_TOKEN=Ваш_Токен_Бота
   ADMINS=Ваш_Telegram_ID
   DB_PATH=movies_bot.db
   ```

5. **Запустите бота:**
   ```bash
   python main.py
   ```

---

## 🇬🇧 English

### 📝 About The Project
This Telegram bot allows users to search and view movies using dedicated numeric codes. For channel and group owners, a mandatory subscription check system is integrated to boost channel membership. The project is designed with a fully asynchronous architecture and is compatible with Python 3.14.4.

### ✨ Features
* **🎬 Movie Search by Code:** Users input a numeric code to instantly retrieve the corresponding video.
* **🔗 Mandatory Channel Subscription:** Restricts access to movies until the user joins specified sponsor channels.
* **🛡️ Multi-tier Administration:**
  * **Super Admin (via `.env`):** Owner of the bot, with permissions to add/remove database administrators.
  * **Database Admin (via DB):** Authorized helpers who can manage movies, sponsor channels, and statistics.
* **📊 Statistics Overview:** Shows total users, banned users, and movies inside the database.
* **📢 Broadcasting System:** Safely copies promotional messages to all users while respecting Telegram's API rate limits.
* **💾 Asynchronous SQLite Connection:** Thread-safe execution using modern async context managers to avoid threading errors in Python 3.14.

### 🚀 Installation & Setup

1. **Clone the Repository:**
   ```bash
   git clone https://github.com/xurshid22/telegram-kino-bot-tizimi.git
   cd telegram-kino-bot-tizimi/telegram_bot
   ```

2. **Initialize Virtual Environment:**
   ```bash
   python -m venv venv
   # Windows:
   .\venv\Scripts\activate
   # Linux/macOS:
   source venv/bin/activate
   ```

3. **Install Requirements:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment `.env`:**
   Create a `.env` file in the `telegram_bot` directory:
   ```env
   BOT_TOKEN=your_bot_token
   ADMINS=your_telegram_id
   DB_PATH=movies_bot.db
   ```

5. **Run the Application:**
   ```bash
   python main.py
   ```
