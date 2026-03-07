import logging
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
import sys
import asyncio
from aiogram import Bot, Dispatcher, Router
from aiogram.filters import CommandStart
from aiogram.types import Message
from exam import teach_center
router_start = Router()
@router_start.message(CommandStart())
async def cmd_start_info(message: Message):
    await message.answer('Вы попали в регистрацию учебного центра\n'
                         'Что бы начать регистрацию введите команду /registration')
logging.basicConfig(level=logging.INFO, stream=sys.stdout)
async def main():
    bot = Bot(token="8180330555:AAEL_Qoke7iprz4YWsg0jiLE4amEW1Y5p4I",default=DefaultBotProperties(parse_mode=ParseMode.HTML))
    dp = Dispatcher()
    dp.include_routers(router_start,teach_center.router)
    await dp.start_polling(bot)
    await bot.delete_webhook(drop_pending_updates=True)
if __name__ == "__main__":
    asyncio.run(main())