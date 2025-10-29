import asyncio

from aiogram import Bot, Dispatcher, F
from aiogram.types import Message
from aiogram.filters.command import CommandStart
from aiogram.filters import Command
bot = Bot(token="8200360038:AAE3Qsa8PY4IaE64YexI4S9Iu5TKTBcghRg")
dp = Dispatcher()
@dp.message(CommandStart())
async def start_handler(message : Message):
    await message.answer("«Привет! Я бот, созданный на aiogram 🎉»")
    await message.delete()
@dp.message(Command("help"))
async def help_handler(message: Message):
    await message.answer("список доступных команд: \n/start\n/help\n/delete")
@dp.message(Command("delete"))
async def delete_handler(message: Message):
    await message.delete()
@dp.message()
async def message_handler(message: Message):
    await message.answer("через answer")
    await message.reply("это через reply")
async def main():
    await dp.start_polling(bot)
if __name__ == '__main__':
    asyncio.run(main())