# import asyncio
# import logging
# import re
# from aiogram import Bot,Dispatcher,types
# from aiogram.filters import CommandObject,CommandStart
# from aiogram.filters.command import Command
# from datetime import datetime
# from aiogram.enums.dice_emoji import DiceEmoji
# from config_reader import config
# from aiogram import F
# from aiogram.types import Message
# from aiogram.enums import ParseMode
# from aiogram.utils.formatting import Text,Bold
# from aiogram.utils.formatting import (as_list,as_marked_section,as_key_value,HashTag)
# from aiogram import html
# from aiogram.types import FSInputFile,URLInputFile,BufferedInputFile
# from aiogram.utils.media_group import MediaGroupBuilder
# logging.basicConfig(level=logging.INFO)
# bot=Bot(token='8180330555:AAHUUKpbichVQjk4PlnOuG9t9SlDdMEeuzE')
# dp=Dispatcher()
# @dp.message(Command('start'))
# async def cmd_start(message: types.Message):
#     await message.answer('Hello!')
# @dp.message(F.photo)
# async def download_photo(message:Message,bot: Bot):
#     await bot.download(message.photo[-1],destination=f'C:/Users/user/PycharmProjects/TELEGARME_BOTE{message.photo[-1].file_id}.png')
# @dp.message(F.sticker)
# async def download_sticker(message:Message,bot:Bot):
#     await bot.download(message.sticker,destination=f'C:/Users/user/PycharmProjects/TELEGARME_BOTE{message.sticker.file_id}.webp')
# async def main():
#     await dp.start_polling(bot)
# if __name__=='__main__':
#     asyncio.run(main())