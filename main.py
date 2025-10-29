# import asyncio
#
# from aiogram import Bot, Dispatcher, F
# from aiogram.types import Message
# from aiogram.filters.command import CommandStart
# from aiogram.filters import Command
# #token - это спец ключ даётся телеграмм
# #Bot - это сущность нашего Бота
# bot = Bot(token="8200360038:AAE3Qsa8PY4IaE64YexI4S9Iu5TKTBcghRg")
# #Dispather - это сущность который маршрутизирует события Бота(ов)
# dp = Dispatcher()
# #dp.message() -> обработчик сообщений
# #CommandStart -> фильтр для команды /start
# @dp.message(CommandStart())
# async def start_handler(message : Message):
#     await message.answer("Hello")
#     await message.reply("Ответил")
#     await message.delete()
#     print(Message.from_user)
#     print(message.chat.type)
#     print(message.contact)
#     # message.video
#     # message.voice
#     # message.sticker
#     # message.contact
#     # message.document
#     # await message.answer
# @dp.message(Command("about","help"))
# async def about_handler(message: Message):
#     await message.answer("About")
# @dp.message(F.document)
# async def doc_handler(message: Message):
#     await message.answer_document(message.document.file_id)
# @dp.message()# Обрабатывает все сообщения
# async def text_handler(message: Message):
#     await message.answer(message.text)
# @dp.message()
# async def voice_handler(message: Message):
#     await message.answer(message.voice.file_id)
# @dp.message()
# async def sticker_handler(message: Message):
#     await message.answer(message.sticker.file_id)
# @dp.message()
# async def photo_handler(message: Message):
#     await message.answer(message.photo[0].file_id)
#
#
# #Message -> тип События в котором отправляется сообщение
# #Аттрибуты
# #Text(str) -> Текст сообщение
# #from_user(user) -> пользователь отправивший сообщение
# #chat -> Чат в котором отправлено сообщение
# #photo(PhotoSize) -> фото отправленное Боту
# #contact() -> Контакт который отправлен Боту
# #video(Video) ->
# #sticker(Sticker) ->
# #voice(Voice) ->
# #animation(Animation) ->
# #document(Document) ->
# #location(Location) ->
# #Методы
# #answer методы -> отправка сообщений
# #reply методы -> ответь сообщение
# #delete -> удаляет обработанные методы
# #User -> Моделька Пользователя
# #https://docs.aiogram.dev/en/v3.22.0/api/types/user.html#module-aiogram.types.user
# #id(int) -> Айди пользователя
# #full_name(str) -> Полное имя
# #username(str) -> Имя пользователя опционально
# #https://docs.aiogram.dev/en/v3.22.0/api/types/message.html#module-aiogram.types.message
# async def main():
#     await dp.start_polling(bot)
# if __name__ == '__main__':
#     asyncio.run(main())