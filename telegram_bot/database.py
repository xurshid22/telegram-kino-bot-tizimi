import aiosqlite
from datetime import datetime
from contextlib import asynccontextmanager
from config import settings

DB_PATH = settings.DB_PATH

@asynccontextmanager
async def get_db():
    """Asinxron SQLite ulanishi uchun context manager"""
    async with aiosqlite.connect(DB_PATH) as db:
        yield db

async def init_db():
    """Ma'lumotlar bazasi jadvallarini yaratish"""
    async with get_db() as db:
        # Users (Foydalanuvchilar) jadvali
        await db.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                telegram_id TEXT UNIQUE NOT NULL,
                username TEXT,
                joined_at TEXT NOT NULL,
                status TEXT NOT NULL DEFAULT 'active'
            )
        """)
        
        # Movies (Kinolar) jadvali
        await db.execute("""
            CREATE TABLE IF NOT EXISTS movies (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                code TEXT UNIQUE NOT NULL,
                title TEXT NOT NULL,
                file_id TEXT NOT NULL,
                link TEXT,
                views_count INTEGER DEFAULT 0
            )
        """)
        
        # Sponsor (Homiy) kanallar jadvali
        await db.execute("""
            CREATE TABLE IF NOT EXISTS channels (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                channel_id TEXT UNIQUE NOT NULL,
                title TEXT NOT NULL,
                invite_link TEXT NOT NULL
            )
        """)

        # Admins (Adminlar) jadvali
        await db.execute("""
            CREATE TABLE IF NOT EXISTS admins (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                telegram_id TEXT UNIQUE NOT NULL,
                username TEXT,
                added_at TEXT NOT NULL
            )
        """)
        await db.commit()

# --- FOYDALANUVCHILAR BILAN ISHLASH ---
async def add_user(telegram_id: str, username: str | None) -> bool:
    async with get_db() as db:
        try:
            now = datetime.now().isoformat()
            await db.execute(
                "INSERT INTO users (telegram_id, username, joined_at, status) VALUES (?, ?, ?, 'active')",
                (str(telegram_id), username, now)
            )
            await db.commit()
            return True
        except aiosqlite.IntegrityError:
            # Username o'zgargan bo'lsa yangilaymiz
            await db.execute(
                "UPDATE users SET username = ? WHERE telegram_id = ?",
                (username, str(telegram_id))
            )
            await db.commit()
            return False

async def get_user_status(telegram_id: str) -> str | None:
    async with get_db() as db:
        async with db.execute("SELECT status FROM users WHERE telegram_id = ?", (str(telegram_id),)) as cursor:
            row = await cursor.fetchone()
            return row[0] if row else None

async def get_all_users():
    async with get_db() as db:
        async with db.execute("SELECT telegram_id, username, status FROM users") as cursor:
            return await cursor.fetchall()

# --- KINOLAR BILAN ISHLASH ---
async def add_movie(code: str, title: str, file_id: str, link: str | None = None) -> bool:
    async with get_db() as db:
        try:
            await db.execute(
                "INSERT INTO movies (code, title, file_id, link, views_count) VALUES (?, ?, ?, ?, 0)",
                (str(code), title, file_id, link)
            )
            await db.commit()
            return True
        except aiosqlite.IntegrityError:
            return False

async def get_movie(code: str):
    async with get_db() as db:
        async with db.execute("SELECT id, code, title, file_id, link, views_count FROM movies WHERE code = ?", (str(code),)) as cursor:
            return await cursor.fetchone()

async def increment_movie_views(code: str):
    async with get_db() as db:
        await db.execute("UPDATE movies SET views_count = views_count + 1 WHERE code = ?", (str(code),))
        await db.commit()

async def delete_movie(code: str) -> bool:
    async with get_db() as db:
        cursor = await db.execute("DELETE FROM movies WHERE code = ?", (str(code),))
        await db.commit()
        return cursor.rowcount > 0

# --- HOMIY KANALLAR BILAN ISHLASH ---
async def add_channel(channel_id: str, title: str, invite_link: str) -> bool:
    async with get_db() as db:
        try:
            await db.execute(
                "INSERT INTO channels (channel_id, title, invite_link) VALUES (?, ?, ?)",
                (str(channel_id), title, invite_link)
            )
            await db.commit()
            return True
        except aiosqlite.IntegrityError:
            return False

async def get_channels():
    async with get_db() as db:
        async with db.execute("SELECT id, channel_id, title, invite_link FROM channels") as cursor:
            return await cursor.fetchall()

async def delete_channel(channel_id: str) -> bool:
    async with get_db() as db:
        cursor = await db.execute("DELETE FROM channels WHERE channel_id = ?", (str(channel_id),))
        await db.commit()
        return cursor.rowcount > 0

# --- STATISTIKA ---
async def get_db_stats():
    async with get_db() as db:
        async with db.execute("SELECT COUNT(*) FROM users") as c1:
            total_users = (await c1.fetchone())[0]
        async with db.execute("SELECT COUNT(*) FROM users WHERE status = 'banned'") as c2:
            banned_users = (await c2.fetchone())[0]
        async with db.execute("SELECT COUNT(*) FROM movies") as c3:
            total_movies = (await c3.fetchone())[0]
        return {
            "total_users": total_users,
            "banned_users": banned_users,
            "total_movies": total_movies
        }

# --- ADMINLAR BILAN ISHLASH ---
async def add_admin(telegram_id: str, username: str | None = None) -> bool:
    async with get_db() as db:
        try:
            now = datetime.now().isoformat()
            await db.execute(
                "INSERT INTO admins (telegram_id, username, added_at) VALUES (?, ?, ?)",
                (str(telegram_id), username, now)
            )
            await db.commit()
            return True
        except aiosqlite.IntegrityError:
            return False

async def is_db_admin(telegram_id: str) -> bool:
    async with get_db() as db:
        async with db.execute("SELECT 1 FROM admins WHERE telegram_id = ?", (str(telegram_id),)) as cursor:
            row = await cursor.fetchone()
            return row is not None

async def get_all_admins():
    async with get_db() as db:
        async with db.execute("SELECT telegram_id, username FROM admins") as cursor:
            return await cursor.fetchall()

async def delete_admin(telegram_id: str) -> bool:
    async with get_db() as db:
        cursor = await db.execute("DELETE FROM admins WHERE telegram_id = ?", (str(telegram_id),))
        await db.commit()
        return cursor.rowcount > 0
