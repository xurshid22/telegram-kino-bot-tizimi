from aiogram import Router, Bot, F
from aiogram.types import Message, CallbackQuery, InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.filters import Command

import database as db

user_router = Router()

async def check_user_subscriptions(bot: Bot, user_id: int) -> list[tuple]:
    """Foydalanuvchining barcha homiy kanallarga a'zoligini tekshirish"""
    channels = await db.get_channels()
    not_subscribed = []
    
    for ch in channels:
        ch_id = ch[1]
        ch_title = ch[2]
        ch_link = ch[3]
        try:
            member = await bot.get_chat_member(chat_id=ch_id, user_id=user_id)
            if member.status in ["left", "kicked"]:
                not_subscribed.append((ch_title, ch_link))
        except Exception:
            # Agar bot kanalga admin bo'lmasa yoki kanal topilmasa
            not_subscribed.append((ch_title, ch_link))
            
    return not_subscribed

async def send_movie_response(message: Message, movie: tuple, movie_code: str):
    """Kinoni yuborish (avval video shaklida, xatolik bo'lsa link shaklida)"""
    await db.increment_movie_views(movie_code)
    
    share_btn = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(
            text="🚀 Do'stlarga ulashish",
            switch_inline_query=f"Kino kodi: {movie_code}"
        )]
    ])
    
    # movie structure: (id, code, title, file_id, link, views_count)
    caption = (
        f"🎬 <b>Nomi:</b> {movie[2]}\n"
        f"🔢 <b>Kino kodi:</b> {movie[1]}\n"
        f"👁 <b>Ko'rishlar soni:</b> {movie[5] + 1}"
    )
    
    try:
        await message.answer_video(
            video=movie[3],
            caption=caption,
            reply_markup=share_btn
        )
    except Exception:
        if movie[4]:
            await message.answer(
                f"{caption}\n\n🔗 <b>Kino ko'rish uchun havola:</b> {movie[4]}",
                reply_markup=share_btn
            )
        else:
            await message.answer(
                f"{caption}\n\n⚠️ Video yuborishda xatolik yuz berdi (Noto'g'ri Telegram File ID yoki havola yo'q)."
            )

@user_router.message(Command("start"))
async def cmd_start(message: Message):
    # Foydalanuvchini bazaga qo'shish
    await db.add_user(str(message.from_user.id), message.from_user.username)
    
    greeting = (
        f"👋 <b>Assalomu alaykum, {message.from_user.full_name}!</b>\n\n"
        f"🎬 <b>Kino Botga xush kelibsiz!</b>\n\n"
        f"📥 Kino kodini yuboring va kinoni tomosha qiling.\n"
        f"ℹ️ Misol uchun: <b>105</b>\n\n"
        f"📌 <b>Eslatma:</b> Botdan to'liq foydalanish uchun homiy kanallarga a'zo bo'ling."
    )
    await message.answer(greeting)

@user_router.callback_query(F.data.startswith("check_sub_"))
async def callback_check_sub(callback: CallbackQuery, bot: Bot):
    user_id = callback.from_user.id
    data_parts = callback.data.split("_")
    movie_code = data_parts[2] if len(data_parts) > 2 else ""

    not_subscribed = await check_user_subscriptions(bot, user_id)
    
    if not_subscribed:
        await callback.answer(
            "⚠️ Siz hali barcha kanallarga a'zo bo'lmadingiz! Iltimos, qaytadan tekshirib ko'ring.",
            show_alert=True
        )
        return

    await callback.message.delete()
    await callback.answer("✅ Rahmat! A'zolik tasdiqlandi.", show_alert=True)
    
    if movie_code:
        # Kino kodini qayta qidirish
        movie = await db.get_movie(movie_code)
        if movie:
            await send_movie_response(callback.message, movie, movie_code)
        else:
            await callback.message.answer("❌ Ushbu kod ostidagi kino topilmadi.")

@user_router.message(F.text)
async def handle_movie_search(message: Message, bot: Bot):
    user_id = message.from_user.id
    text = message.text.strip()
    
    # Bloklanganlik tekshiruvi
    status = await db.get_user_status(str(user_id))
    if status == "banned":
        await message.answer("⚠️ Kechirasiz, siz botdan chetlashtirilgansiz.")
        return

    # Faqat raqamdan iboratligini tekshirish
    if not text.isdigit():
        await message.answer("⚠️ Kino qidirish uchun faqat uning raqamli kodini yuboring (Masalan: 101).")
        return

    # Kanallarga a'zolikni tekshirish
    not_subscribed = await check_user_subscriptions(bot, user_id)
    
    if not_subscribed:
        keyboard_buttons = []
        for i, (title, link) in enumerate(not_subscribed, 1):
            keyboard_buttons.append([InlineKeyboardButton(text=f"🔗 {i}-kanal: {title}", url=link)])
            
        # Tekshirish tugmasi (kinoning kodini callback_data ichida uzatamiz)
        keyboard_buttons.append([InlineKeyboardButton(
            text="✅ Tekshirish", 
            callback_data=f"check_sub_{text}"
        )])
        
        reply_markup = InlineKeyboardMarkup(inline_keyboard=keyboard_buttons)
        
        await message.answer(
            "⚠️ <b>Kino ko'rishdan oldin homiy kanallarimizga a'zo bo'lishingiz shart!</b>\n\n"
            "Iltimos, quyidagi kanallarga a'zo bo'ling va keyin <b>'✅ Tekshirish'</b> tugmasini bosing:",
            reply_markup=reply_markup
        )
        return

    # Kino qidirish
    movie = await db.get_movie(text)
    if movie:
        await send_movie_response(message, movie, text)
    else:
        await message.answer(
            "❌ <b>Afsuski, ushbu kod ostida kino topilmadi!</b>\n\n"
            "Kodlarni to'g'ri kiritganingizni qayta tekshirib ko'ring yoki boshqa kod kiriting."
        )
