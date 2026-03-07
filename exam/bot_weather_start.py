import logging
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.types import ReplyKeyboardRemove
import sys
import asyncio
from aiogram import Bot, Dispatcher, Router
from aiogram.filters import CommandStart
from aiogram.types import Message
from exam import kurs,weather
router_start = Router()
@router_start.message(CommandStart())
async def cmd_start_info(message: Message):
    await message.answer('Этот бот создан для того что бы с телеграма'
                         ' можно сразу было узнать погоду и курс валют.'
                         'Чтобы узнать их есть специальные команды вот они:\n'
                         '●/weather с этой командой можно узнать погоду для этого'
                         ' введите после команды название страны и города и вы узнаете'
                         ' сколько градусов в нужном вам регионе.'
                         '\n●/kurs что бы узнать текущий курс валют доллара,'
                         ' евро,рублей в суммах напишите доллар евро или '
                         'рубль после команды что бы узнать их курс в суммах.'
                         '\n●/convertor что бы конвертировать суммы в доллары,рубли'
                         ' или евро и узнать сколько сум будет в долларах или евро'
                         ' или рублях.', reply_markup=ReplyKeyboardRemove())
logging.basicConfig(level=logging.INFO, stream=sys.stdout)
async def main():
    bot = Bot(token="8180330555:AAEL_Qoke7iprz4YWsg0jiLE4amEW1Y5p4I",default=DefaultBotProperties(parse_mode=ParseMode.HTML))
    dp = Dispatcher()
    dp.include_routers(weather.router_pogoda, router_start,kurs.router_kurs)
    await dp.start_polling(bot)
    await bot.delete_webhook(drop_pending_updates=True)
if __name__ == "__main__":
    asyncio.run(main())
