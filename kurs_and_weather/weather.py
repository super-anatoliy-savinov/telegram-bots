import logging
import asyncio
import sys

import requests
from aiogram import Bot, Dispatcher,Router,F
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import StatesGroup, State
from aiogram.types import Message
from aiogram.filters import Command
async def weather(city_name):
    API_key = "0e4a910d79ceda1ebd523d3048725300"
    ssilka = requests.get(f'https://api.openweathermap.org/data/2.5/weather?q={city_name}&appid={API_key}&units=metric')
    b=ssilka.json()
    temp=b['main']['temp']
    name=b['name']
    country=b['sys']['country']
    wind=b['wind']['speed']
class Weather(StatesGroup):
    weather_name=State()
router=Router()
@router.message(Command('weather'))
async def cmd_weather(message: Message,state:FSMContext):
    await message.answer('Напишите нужный город')
    await state.set_state(Weather.weather_name)
@router.message(Weather.weather_name,F.text)
async def weather_go(message:Message,state:FSMContext):
    await weather(city_name=message.text)
    await state.clear()
# @router.message(Weather.weather_name,F.text)
# async def error(message:Message,state:FSMContext):
#     await message.answer('Ошибка такого города не существует')
#     await state.clear()