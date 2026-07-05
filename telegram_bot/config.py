import os
from dotenv import load_dotenv

# .env faylini yuklash
load_dotenv()

class Settings:
    BOT_TOKEN: str = os.getenv("BOT_TOKEN", "")
    ADMINS_STR: str = os.getenv("ADMINS", "")
    DB_PATH: str = os.getenv("DB_PATH", "movies_bot.db")

    @property
    def ADMINS(self) -> list[int]:
        # Admin ID larini ro'yxat shaklida olish
        return [
            int(x.strip()) 
            for x in self.ADMINS_STR.split(",") 
            if x.strip().isdigit()
        ]

settings = Settings()
