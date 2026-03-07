import aiohttp

import requests
from aiogram.types import Message, ReplyKeyboardRemove

from aiogram.filters import Command
from aiogram import Router, F
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import StatesGroup,State
router=Router()
class States(StatesGroup):
    weather_state=State()
@router.message(Command('weather'))
async def weather_typing(message:Message,state:FSMContext):
    await state.set_state(States.weather_state)
    await message.answer('Введите название города:')
@router.message(States.weather_state,F.text)
async def weather(message:Message,state:FSMContext):
    try:
        API_key="0e4a910d79ceda1ebd523d3048725300"
        city_name=message.text
        ssilka = requests.get(
            f'https://api.openweathermap.org/data/2.5/weather?q={city_name}&appid={API_key}&units=metric')
        b = ssilka.json()
        temp = b['main']['temp']
        name = b['name']
        country = b['sys']['country']
        wind = b['wind']['speed']
        await message.answer(f'Температура: {temp}\n'
                             f'Имя города: {name}\n'
                             f'Имя страны: {country}\n'
                             f'Скорость ветра: {wind}',reply_markup=ReplyKeyboardRemove())
    except (requests.exceptions.ConnectionError,KeyError):
        await message.answer('Ошибка что то не так или неправильно введен город',reply_markup=ReplyKeyboardRemove())
    await state.clear()

# async def kurs(city_name):
#
#     API_key = "0e4a910d79ceda1ebd523d3048725300"
#     url=f"https://api.openweathermap.org/data/2.5/weather?q={city_name}&appid={API_key}&units=metric"
#     async with aiohttp.ClientSession as session:
#         async with session.get(url) as req:
#             await req.json()
#
#
# @router.message(States.weather_state,F.text)
# async def k(message:Message,state:FSMContext):
#     b = kurs(message.text)
#     await message.answer(b)
#     # temp = b['main']['temp']
#     # name = b['name']
#     # country = b['sys']['country']
#     # wind = b['wind']['speed']