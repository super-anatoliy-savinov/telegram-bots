from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import StatesGroup,State
from aiogram.types import Message, ReplyKeyboardRemove
import requests
from aiogram.filters import Command
from aiogram import F, Router
router_pogoda = Router()
class Pogoda(StatesGroup):
    pogoda_name=State()
@router_pogoda.message(Command('weather'))
async def cmd_pogoda(message:Message,state:FSMContext)->None:
    await state.set_state(Pogoda.pogoda_name)
    await message.answer('Напишите название города')
@router_pogoda.message(Pogoda.pogoda_name,F.text)
async def pogoda_v_gorode(message:Message,state:FSMContext)->None:
        try:
            city_name=message.text
            API_key = "0e4a910d79ceda1ebd523d3048725300"
            ssilka = requests.get(
                f'https://api.openweathermap.org/data/2.5/weather?q={city_name}&appid={API_key}&units=metric')
            b = ssilka.json()
            temp = b['main']['temp']
            name = b['name']
            country = b['sys']['country']
            wind = b['wind']['speed']
            await message.answer(f'Погода в городе: {name}.\n'
                         f'Температура: {temp}\n'
                         f'Страна: {country}\n'
                         f'Скорость ветра: {wind}',reply_markup=ReplyKeyboardRemove())

        except (requests.exceptions.ConnectionError, KeyError):
            await message.answer('Ошибка неправильно введен город или что то не так',reply_markup=ReplyKeyboardRemove())
        await state.clear()