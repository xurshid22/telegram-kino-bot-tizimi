# 🎬 Telegram Kino Bot Tizimi (aiogram v3)

Ushbu loyiha asinxron SQLite ma'lumotlar bazasi va zamonaviy **aiogram v3.x** frameworki yordamida yozilgan professional Telegram Kino Bot loyihasidir.

---

## 📂 Fayllar Tuzilishi (Project Structure)

```text
telegram_bot/
│
├── database.py         # Asinxron SQLite bazasi bilan ishlash (users, movies, channels)
├── config.py           # .env fayldan sozlamalarni yuklovchi konfiguratsiya
├── main.py             # Botni ishga tushiruvchi asosiy fayl
├── requirements.txt    # Kerakli Python kutubxonalari ro'yxati
├── .env                # Bot tokeni va adminlar ID ro'yxati (Sozlamalar)
│
└── handlers/
    ├── __init__.py     # Routerlarni paketga birlashtirish
    ├── users.py        # Oddiy foydalanuvchilar, /start, a'zolik tekshiruvi va kino qidirish
    └── admin.py        # Administrator funksiyalari (kino qo'shish, o'chirish, reklama tarqatish)
```

---

## 🛠️ Ishga tushirish Bosqichlari (Setup Instructions)

### 1-Bosqich: Python-ni o'rnatish
Kompyuteringizda **Python 3.10** yoki undan yuqori versiya o'rnatilgan bo'lishi shart. Agar o'rnatilmagan bo'lsa, [python.org](https://www.python.org/) saytidan yuklab oling va o'rnating.

### 2-Bosqich: Kutubxonalarni o'rnatish
Terminal (yoki CMD) oynasini ochib, loyiha joylashgan papkaga kiring va quyidagi buyruqni bosing:
```bash
pip install -r requirements.txt
```

### 3-Bosqich: Sozlamalarni kiritish (`.env`)
`.env` faylini matn muharriri yordamida oching va quyidagi qiymatlarni sozlang:
- **BOT_TOKEN**: BotFather-dan olgan Telegram Bot Tokeningizni yozing.
- **ADMINS**: Administratorlarning Telegram ID raqamlarini kiriting (vergul bilan ajratilgan holda).

> **💡 Telegram ID-ni qanday bilish mumkin?** Telegram-da [@userinfobot](https://t.me/userinfobot) botiga start bosing, u sizga ID raqamingizni yuboradi.

### 4-Bosqich: Botni ishga tushirish
Hamma narsa tayyor bo'lgach, terminalda loyiha papkasida turib quyidagi buyruq orqali botni faollashtiring:
```bash
python main.py
```

---

## 🌟 Bot Imkoniyatlari va Buyruqlar

### 👤 Foydalanuvchi buyruqlari:
- `/start` — Botni ishga tushirish va bazaga a'zo bo'lish.
- **Kino kodi (masalan: 101)** — Kod yuborilganda, bot avval foydalanuvchini homiy kanallarga a'zoligini tekshiradi, a'zo bo'lsa kinoni yuboradi.

### 👑 Administrator buyruqlari:
*Faqat `.env` dagi **ADMINS** ro'yxatida mavjud bo'lgan ID lar uchun ishlaydi.*
- `/admin` — Admin boshqaruv menyusini ochish (tugmalar ko'rinishida).
- **📊 Statistika** — Bot a'zolari va kinolar sonini ko'rish.
- **🎬 Kino Qo'shish** — Bosqichma-bosqich (FSM) kino kodi, nomi, videosi (file_id) va muqobil linkini qo'shish.
- **🗑 Kino O'chirish** — Kino kodini yuborib uni bazadan butunlay o'chirish.
- **🔗 Homiy Kanallar** — Majburiy obuna kanallarini ulash, o'chirish yoki ro'yxatini ko'rish.
- **📢 Reklama yuborish** — Barcha faol a'zolarga rasm, video, matn yoki klaviatura ko'rinishidagi reklamalarni 100% nusxalash (copy) yo'li bilan tarqatish.

---

## ⚡ ZIP formatda yuklab olish

Loyihaning barcha fayllari (shu jumladan visual dashboard interfeysi va ushbu Python bot kodlari) to'liq holda birga joylashtirildi. Dasturni kompyuteringizga yuklab olish uchun:
1. Chap yoki o'ng burchakdagi **Settings** (yoki tepadagi menyu) bo'limiga kiring.
2. **Export as ZIP** tugmasini bosing.
3. Yuklab olingan arxiv faylini ochib, undagi `telegram_bot` papkasidan foydalaning!
