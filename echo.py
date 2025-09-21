from aiogram import Bot,Dispatcher
from aiogram.filters import Command, CommandStart
from aiogram.types import Message
from environs import Env
import asyncio

env = Env()
env.read_env()
TOKEN=env.str("TOKEN")

bot = Bot(token=TOKEN)

db=Dispatcher()


@db.message(CommandStart())
async def salom(message: Message):
    await message.answer(f"salom {message.from_user.first_name} Xush kelibsiz!")


@db.message()
async def salom(message:Message):

    print(f"{message.from_user.id}--{message.from_user.first_name}===>{message.text}")
    await message.answer(f" siz {message.text} yozdingiz")


async def main():
    print("bot ishga tushdi")
    await db.start_polling(bot)

asyncio.run(main())