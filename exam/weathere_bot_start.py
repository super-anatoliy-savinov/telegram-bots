import asyncio
import logging
import sys

from aiogram import Router,Bot,Dispatcher
from aiogram.types import Message, ReplyKeyboardRemove
from aiogram.filters import Command,CommandStart
from kurs_and_weather.config import token
from exam import weather2,kurss
router_start=Router()
@router_start.message(CommandStart())
async def start(message:Message):
    await message.answer('/weather;/kurs;/convertor',reply_markup=ReplyKeyboardRemove())
logging.basicConfig(level=logging.INFO,stream=sys.stdout)
async def main():
    bot=Bot(token=token)
    dp=Dispatcher()
    dp.include_routers(router_start,weather2.router,kurss.router)
    await dp.start_polling(bot)
    await bot.delete_webhook(drop_pending_updates=True)
if __name__=='__main__':
    asyncio.run(main())
