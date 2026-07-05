from aiogram import Router, Bot, F
from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton, ReplyKeyboardRemove
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
import asyncio

from config import settings
import database as db

admin_router = Router()

# Admin FSM holatlari
class MovieAddState(StatesGroup):
    code = State()
    title = State()
    file_id = State()
    link = State()

class MovieDeleteState(StatesGroup):
    code = State()

class SponsorAddState(StatesGroup):
    channel_id = State()
    title = State()
    invite_link = State()

class SponsorDeleteState(StatesGroup):
    channel_id = State()

class BroadcastState(StatesGroup):
    message = State()

# Yangi Admin FSM holatlari (faqat Super Admin uchun)
class AdminAddState(StatesGroup):
    telegram_id = State()
    username = State()

class AdminDeleteState(StatesGroup):
    telegram_id = State()

# Adminlikni tekshirish filteri
async def is_admin_filter(message: Message) -> bool:
    user_id = str(message.from_user.id)
    # .env faylidagi super adminlar
    if message.from_user.id in settings.ADMINS:
        return True
    # Ma'lumotlar bazasidagi adminlar
    return await db.is_db_admin(user_id)

# Admin filterini butun router xabarlari uchun qo'llaymiz
admin_router.message.filter(is_admin_filter)

# Super adminlikni tekshirish funksiyasi
def is_super_admin(user_id: int) -> bool:
    return user_id in settings.ADMINS

# Admin bosh menyu klaviaturasi
def get_admin_keyboard(user_id: int):
    keyboard = [
        [KeyboardButton(text="📊 Statistika"), KeyboardButton(text="🎬 Kino Qo'shish")],
        [KeyboardButton(text="🗑 Kino O'chirish"), KeyboardButton(text="🔗 Homiy Kanallar")],
        [KeyboardButton(text="📢 Reklama yuborish")]
    ]
    # Agar foydalanuvchi super admin bo'lsa, "Adminlar Boshqaruvi" tugmasini qo'shamiz
    if is_super_admin(user_id):
        keyboard.append([KeyboardButton(text="👥 Adminlar Boshqaruvi")])
        
    keyboard.append([KeyboardButton(text="🚪 Menyudan chiqish")])
    
    return ReplyKeyboardMarkup(
        keyboard=keyboard,
        resize_keyboard=True
    )

# Homiy kanallar boshqaruvi klaviaturasi
def get_sponsor_keyboard():
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="➕ Kanal Qo'shish"), KeyboardButton(text="❌ Kanal O'chirish")],
            [KeyboardButton(text="🔙 Orqaga")]
        ],
        resize_keyboard=True
    )

# Admin boshqaruvi klaviaturasi (Faqat Super Admin uchun)
def get_admin_management_keyboard():
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="➕ Admin Qo'shish"), KeyboardButton(text="❌ Admin O'chirish")],
            [KeyboardButton(text="🔙 Orqaga")]
        ],
        resize_keyboard=True
    )

@admin_router.message(Command("admin"))
async def cmd_admin(message: Message):
    await message.answer(
        "👋 <b>Kino Bot Administrator Paneliga xush kelibsiz!</b>\n\nKerakli funksiyani tanlang:",
        reply_markup=get_admin_keyboard(message.from_user.id)
    )

@admin_router.message(F.text == "🚪 Menyudan chiqish")
async def cmd_exit(message: Message):
    await message.answer("Menyudan chiqildi.", reply_markup=ReplyKeyboardRemove())

@admin_router.message(Command("cancel"))
async def cancel_handler(message: Message, state: FSMContext):
    current_state = await state.get_state()
    if current_state is None:
        return
        
    await state.clear()
    
    # Qaysi jarayon bekor qilinganiga qarab mos menyuni qaytaramiz
    if current_state and ("Sponsor" in current_state):
        await message.answer("Jarayon bekor qilindi.", reply_markup=get_sponsor_keyboard())
    elif current_state and ("Admin" in current_state):
        await message.answer("Jarayon bekor qilindi.", reply_markup=get_admin_management_keyboard())
    else:
        await message.answer("Jarayon bekor qilindi.", reply_markup=get_admin_keyboard(message.from_user.id))

@admin_router.message(F.text == "📊 Statistika")
async def admin_stats(message: Message):
    stats = await db.get_db_stats()
    text = (
        f"📊 <b>Bot Statistikasi:</b>\n\n"
        f"👥 <b>Jami foydalanuvchilar:</b> {stats['total_users']} ta\n"
        f"🚫 <b>Bloklanganlar:</b> {stats['banned_users']} ta\n"
        f"🎬 <b>Jami kinolar soni:</b> {stats['total_movies']} ta"
    )
    await message.answer(text, reply_markup=get_admin_keyboard(message.from_user.id))

# --- KINO QO'SHISH (FSM) ---
@admin_router.message(F.text == "🎬 Kino Qo'shish")
async def movie_add_start(message: Message, state: FSMContext):
    await state.set_state(MovieAddState.code)
    await message.answer("🔢 <b>Kino kodini kiriting (Masalan: 105):</b>\n\n<i>Bekor qilish uchun /cancel yozing.</i>", reply_markup=ReplyKeyboardRemove())

@admin_router.message(MovieAddState.code)
async def movie_add_code(message: Message, state: FSMContext):
    code = message.text.strip()
    if not code.isdigit():
        await message.answer("⚠️ Kino kodi faqat raqamdan iborat bo'lishi kerak. Qaytadan kiriting:")
        return
        
    exists = await db.get_movie(code)
    if exists:
        await message.answer("⚠️ Ushbu kod ostida kino allaqachon mavjud! Boshqa kod kiriting:")
        return

    await state.update_data(code=code)
    await state.set_state(MovieAddState.title)
    await message.answer("🎬 <b>Kino nomini kiriting:</b>")

@admin_router.message(MovieAddState.title)
async def movie_add_title(message: Message, state: FSMContext):
    await state.update_data(title=message.text)
    await state.set_state(MovieAddState.file_id)
    await message.answer("📹 <b>Kino videosini yuboring yoki uning Telegram file_id sini matn shaklida yuboring:</b>")

@admin_router.message(MovieAddState.file_id)
async def movie_add_file_id(message: Message, state: FSMContext):
    file_id = ""
    if message.video:
        file_id = message.video.file_id
    else:
        file_id = message.text.strip()

    await state.update_data(file_id=file_id)
    await state.set_state(MovieAddState.link)
    await message.answer("🔗 <b>Muqobil havolani (link) kiriting (havola bo'lmasa 'yo'q' deb yuboring):</b>")

@admin_router.message(MovieAddState.link)
async def movie_add_link(message: Message, state: FSMContext):
    link_text = message.text.strip()
    link = None if link_text.lower() in ["yo'q", "yoq", "none"] else link_text

    data = await state.get_data()
    await db.add_movie(data['code'], data['title'], data['file_id'], link)
    
    await state.clear()
    await message.answer(
        f"✅ <b>Kino muvaffaqiyatli qo'shildi!</b>\n\n"
        f"🔢 Kodi: <code>{data['code']}</code>\n"
        f"🎬 Nomi: {data['title']}",
        reply_markup=get_admin_keyboard(message.from_user.id)
    )

# --- KINO O'CHIRISH (FSM) ---
@admin_router.message(F.text == "🗑 Kino O'chirish")
async def movie_delete_start(message: Message, state: FSMContext):
    await state.set_state(MovieDeleteState.code)
    await message.answer("🔢 <b>O'chirmoqchi bo'lgan kino kodini yuboring:</b>\n\n<i>Bekor qilish uchun /cancel yozing.</i>", reply_markup=ReplyKeyboardRemove())

@admin_router.message(MovieDeleteState.code)
async def movie_delete_code(message: Message, state: FSMContext):
    code = message.text.strip()
    success = await db.delete_movie(code)
    await state.clear()
    
    if success:
        await message.answer(f"✅ Kod {code} bo'lgan kino bazadan o'chirildi!", reply_markup=get_admin_keyboard(message.from_user.id))
    else:
        await message.answer(f"❌ Kod {code} bo'lgan kino topilmadi. Qayta tekshiring.", reply_markup=get_admin_keyboard(message.from_user.id))

# --- HOMIY KANALLAR (Sponsor) ---
@admin_router.message(F.text == "🔗 Homiy Kanallar")
async def sponsor_menu(message: Message):
    channels = await db.get_channels()
    text = "🔗 <b>Homiy kanallar ro'yxati:</b>\n\n"
    if not channels:
        text += "<i>Hozircha homiy kanallar mavjud emas.</i>"
    else:
        for idx, ch in enumerate(channels, 1):
            text += f"{idx}. ID: <code>{ch[1]}</code>\n   Nomi: {ch[2]}\n   Havola: {ch[3]}\n\n"
            
    await message.answer(text, reply_markup=get_sponsor_keyboard())

@admin_router.message(F.text == "🔙 Orqaga")
async def sponsor_back(message: Message):
    await message.answer("Asosiy admin menyu:", reply_markup=get_admin_keyboard(message.from_user.id))

@admin_router.message(F.text == "➕ Kanal Qo'shish")
async def sponsor_add_start(message: Message, state: FSMContext):
    await state.set_state(SponsorAddState.channel_id)
    await message.answer(
        "🆔 <b>Kanal ID raqamini kiriting (Masalan: -100123456789):\n\nBot ushbu kanalda administrator bo'lishi shart!</b>\n\n"
        "<i>Bekor qilish uchun /cancel yozing.</i>",
        reply_markup=ReplyKeyboardRemove()
    )

@admin_router.message(SponsorAddState.channel_id)
async def sponsor_add_id(message: Message, state: FSMContext):
    channel_id = message.text.strip()
    await state.update_data(channel_id=channel_id)
    await state.set_state(SponsorAddState.title)
    await message.answer("📛 <b>Kanal nomini kiriting (Masalan: Kino Olami):</b>")

@admin_router.message(SponsorAddState.title)
async def sponsor_add_title(message: Message, state: FSMContext):
    await state.update_data(title=message.text)
    await state.set_state(SponsorAddState.invite_link)
    await message.answer("🔗 <b>Kanalga taklif havolasini kiriting (invite link):</b>")

@admin_router.message(SponsorAddState.invite_link)
async def sponsor_add_link(message: Message, state: FSMContext):
    invite_link = message.text.strip()
    data = await state.get_data()
    
    await db.add_channel(data['channel_id'], data['title'], invite_link)
    await state.clear()
    await message.answer("✅ <b>Homiy kanal muvaffaqiyatli qo'shildi!</b>", reply_markup=get_sponsor_keyboard())

@admin_router.message(F.text == "❌ Kanal O'chirish")
async def sponsor_delete_start(message: Message, state: FSMContext):
    await state.set_state(SponsorDeleteState.channel_id)
    await message.answer(
        "🆔 <b>O'chirmoqchi bo'lgan homiy kanal IDsini yuboring (Masalan: -100123456789):</b>\n\n"
        "<i>Bekor qilish uchun /cancel yozing.</i>",
        reply_markup=ReplyKeyboardRemove()
    )

@admin_router.message(SponsorDeleteState.channel_id)
async def sponsor_delete_process(message: Message, state: FSMContext):
    ch_id = message.text.strip()
    success = await db.delete_channel(ch_id)
    await state.clear()
    if success:
        await message.answer("✅ Homiy kanal bazadan muvaffaqiyatli o'chirildi!", reply_markup=get_sponsor_keyboard())
    else:
        await message.answer("❌ Bunday IDga ega kanal topilmadi.", reply_markup=get_sponsor_keyboard())

# --- ADMINLAR BOSHQARUVI (Faqat Super Admin uchun) ---
@admin_router.message(F.text == "👥 Adminlar Boshqaruvi")
async def admin_management_menu(message: Message):
    if not is_super_admin(message.from_user.id):
        await message.answer("⚠️ Kechirasiz, sizda ushbu amal uchun ruxsat yo'q.")
        return
        
    admins = await db.get_all_admins()
    text = "👥 <b>Qo'shimcha adminlar ro'yxati (Bazada):</b>\n\n"
    if not admins:
        text += "<i>Hozircha qo'shimcha adminlar mavjud emas.</i>"
    else:
        for idx, adm in enumerate(admins, 1):
            username_str = f" (@{adm[1]})" if adm[1] else ""
            text += f"{idx}. ID: <code>{adm[0]}</code>{username_str}\n"
            
    await message.answer(text, reply_markup=get_admin_management_keyboard())

@admin_router.message(F.text == "➕ Admin Qo'shish")
async def admin_add_start(message: Message, state: FSMContext):
    if not is_super_admin(message.from_user.id):
        await message.answer("⚠️ Kechirasiz, sizda ushbu amal uchun ruxsat yo'q.")
        return
        
    await state.set_state(AdminAddState.telegram_id)
    await message.answer(
        "🆔 <b>Yangi adminning Telegram ID raqamini yuboring (Masalan: 123456789):</b>\n\n"
        "<i>Bekor qilish uchun /cancel yozing.</i>",
        reply_markup=ReplyKeyboardRemove()
    )

@admin_router.message(AdminAddState.telegram_id)
async def admin_add_id(message: Message, state: FSMContext):
    telegram_id = message.text.strip()
    if not telegram_id.isdigit():
        await message.answer("⚠️ Telegram ID faqat raqamdan iborat bo'lishi kerak. Qayta yozing:")
        return
        
    await state.update_data(telegram_id=telegram_id)
    await state.set_state(AdminAddState.username)
    await message.answer("📛 <b>Admin taxallusini kiriting (username) (masalan: admin_user; taxallus bo'lmasa 'yo'q' deb yuboring):</b>")

@admin_router.message(AdminAddState.username)
async def admin_add_username(message: Message, state: FSMContext):
    username_text = message.text.strip()
    username = None if username_text.lower() in ["yo'q", "yoq", "none"] else username_text.replace("@", "")

    data = await state.get_data()
    success = await db.add_admin(data['telegram_id'], username)
    await state.clear()
    
    if success:
        await message.answer(f"✅ Yangi admin (ID: <code>{data['telegram_id']}</code>) muvaffaqiyatli qo'shildi!", reply_markup=get_admin_management_keyboard())
    else:
        await message.answer("⚠️ Xatolik yuz berdi. Ushbu ID allaqachon admin bo'limida bo'lishi mumkin.", reply_markup=get_admin_management_keyboard())

@admin_router.message(F.text == "❌ Admin O'chirish")
async def admin_delete_start(message: Message, state: FSMContext):
    if not is_super_admin(message.from_user.id):
        await message.answer("⚠️ Kechirasiz, sizda ushbu amal uchun ruxsat yo'q.")
        return
        
    await state.set_state(AdminDeleteState.telegram_id)
    await message.answer(
        "🆔 <b>O'chirmoqchi bo'lgan adminning Telegram ID raqamini kiriting:</b>\n\n"
        "<i>Bekor qilish uchun /cancel yozing.</i>",
        reply_markup=ReplyKeyboardRemove()
    )

@admin_router.message(AdminDeleteState.telegram_id)
async def admin_delete_process(message: Message, state: FSMContext):
    telegram_id = message.text.strip()
    success = await db.delete_admin(telegram_id)
    await state.clear()
    if success:
        await message.answer(f"✅ Admin (ID: <code>{telegram_id}</code>) bazadan muvaffaqiyatli o'chirildi!", reply_markup=get_admin_management_keyboard())
    else:
        await message.answer("❌ Bunday IDga ega admin topilmadi.", reply_markup=get_admin_management_keyboard())

# --- REKLAMA TARQATISH (BROADCAST) ---
@admin_router.message(F.text == "📢 Reklama yuborish")
async def broadcast_start(message: Message, state: FSMContext):
    await state.set_state(BroadcastState.message)
    await message.answer(
        "📢 <b>Reklama xabarini yuboring.</b>\n\n"
        "Xabar har qanday formatda bo'lishi mumkin (matn, rasm, video, klaviatura va h.k.). "
        "Bot barcha foydalanuvchilarga ushbu xabarni nusxalab tarqatadi.\n"
        "<i>Bekor qilish uchun /cancel deb yozing.</i>",
        reply_markup=ReplyKeyboardRemove()
    )

@admin_router.message(BroadcastState.message)
async def broadcast_send(message: Message, state: FSMContext, bot: Bot):
    await state.clear()
    users = await db.get_all_users()
    
    sent_count = 0
    blocked_count = 0
    
    status_msg = await message.answer("⏳ <i>Reklama tarqatilmoqda... Iltimos kuting.</i>")
    
    for user in users:
        tg_id = user[0]
        try:
            # Xabarni to'g'ridan-to'g'ri foydalanuvchiga nusxalash
            await message.copy_to(chat_id=int(tg_id))
            sent_count += 1
            # Telegram limitlariga tushib qolmaslik uchun
            await asyncio.sleep(0.05)
        except Exception:
            blocked_count += 1
            
    await status_msg.delete()
    await message.answer(
        f"📢 <b>Reklama yakunlandi:</b>\n\n"
        f"✅ <b>Muvaffaqiyatli yuborildi:</b> {sent_count} ta\n"
        f"🚫 <b>Yuborilmadi (botni bloklaganlar):</b> {blocked_count} ta",
        reply_markup=get_admin_keyboard(message.from_user.id)
    )
