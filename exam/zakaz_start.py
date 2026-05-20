import logging
import asyncio
import sys

from aiogram.client.session.aiohttp import AiohttpSession
from aiogram.filters import CommandStart
from aiogram.types import Message
from aiogram import Router, Dispatcher, Bot
from aiogram.fsm.storage.memory import MemoryStorage
from aiogram.fsm.strategy import FSMStrategy
from exam import zakazfood
router=Router()
@router.message(CommandStart())
async def cmd_start(message:Message):
    await message.answer('Этот бот создан для заказа еды,вот основные команды:\n'
                         '/food-заказать еду или напиток из данного выбора,\n')
logging.basicConfig(level=logging.INFO,stream=sys.stdout)
async def main():
    session = AiohttpSession(proxy='http://proxy.server:3128')
    dp = Dispatcher(storage=MemoryStorage(),fsm_strategy=FSMStrategy.CHAT)
    bot = Bot(token='',session=session)
    dp.include_routers(zakazfood.router,router)
    await dp.start_polling(bot)
    await bot.delete_webhook(drop_pending_updates=True)
if __name__ == '__main__':
    asyncio.run(main())