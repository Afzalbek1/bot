from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart
from aiogram.types import Message
import wikipedia
import asyncio
from environs import Env


env = Env()
env.read_env()
TOKEN = env.str("TOKEN")

wikipedia.set_lang("uz")

bot = Bot(TOKEN)
dp = Dispatcher()

@dp.message(CommandStart())
async def start_handler(message: Message):
    await message.answer(
        "Salom! Men Wikipedia botman \n"
    )

@dp.message(F.text)
async def wiki_handler(message: Message):
    query = (message.text or "").strip()
    if not query:
        return
    try:
        summary = wikipedia.summary(query, sentences=2)
        await message.answer(summary)
    except wikipedia.exceptions:
        await message.answer("Kechirasiz, bu mavzu topilmadi")
    except Exception as err:
        print("Xato:", err)
        await message.answer("Xatolik yuz berdi")

async def main():
    print("Wikipedia bot ishga tushdi")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
