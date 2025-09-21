from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart
from aiogram.types import Message
from deep_translator import GoogleTranslator 
from environs import Env
import asyncio

env = Env()
env.read_env()
TOKEN = env.str("TOKEN")

bot = Bot(token=TOKEN)
dp = Dispatcher()

translator = GoogleTranslator(source="uz", target="en")

@dp.message(CommandStart())
async def start_handler(message: Message):
    await message.answer(
        f"Salom {message.from_user.first_name}, xush kelibsiz!\n"
        "Menga o'zbekcha matn yuboring — men uni inglizchaga tarjima qilib beraman."
    )

@dp.message(F.text)
async def translate_handler(message: Message):
    text =message.text.strip()
    try:
        translated=translator.translate(text)
        print(f"{message.from_user.id}--{message.from_user.first_name}==>{text}")
        await message.answer(translated)
    except Exception as e:
        print("error:", e)
        await message.answer("Xatolik")

async def main():
    print("Bot ishga tushdi")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
