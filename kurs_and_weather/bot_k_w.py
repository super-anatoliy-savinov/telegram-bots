import logging
import asyncio
import sys
from aiogram import Bot, Dispatcher,Router
from aiogram.types import Message
from aiogram.filters import CommandStart
from kurs_and_weather import weather,kurs
token_tg='8180330555:AAHDX5a3bKZ_XiSJQV2mpuF0ujjcPygqBxI'
router=Router()
@router.message(CommandStart())
async def start(message: Message):
    await message.answer("Сами поймете что писать что бы узнать нужное")
logging.basicConfig(level=logging.INFO,stream=sys.stdout)
async def main():
    bot=Bot(token=token_tg)
    dp=Dispatcher()
    dp.include_routers(router,weather.router)
    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)
if __name__=="__main__":
    asyncio.run(main())