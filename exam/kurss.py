import requests
from aiogram.fsm.context import FSMContext
from aiogram.types import Message, ReplyKeyboardMarkup, ReplyKeyboardRemove, KeyboardButton

from aiogram.filters import Command

from aiogram import Router, F
from aiogram.fsm.state import StatesGroup,State
def num(a):
    a=str(a)
    a=a.split('.')
    a=a[0]
    b=a[::-1]
    da=''
    d=0
    for i in b:
        d+=1
        da+=i
        if d==3:
            da+=' '
            d=0
    da=da[::-1]
    return da
router=Router()
class States(StatesGroup):
    name_state=State()
    dollar_state=State()
    evro_state=State()
    rubl_state=State()
@router.message(Command('kurs'))
async def kurss(message:Message):
    a = requests.get('https://cbu.uz/ru/arkhiv-kursov-valyut/json/')
    b=a.json()
    dollar=b[0]['Rate']
    evro=b[1]['Rate']
    rubl=b[2]['Rate']
    await message.answer(f'Доллар: {num(dollar)}\n'
                         f'Евро: {num(evro)}\n'
                         f'Рубль: {num(rubl)}',reply_markup=ReplyKeyboardRemove())
@router.message(Command('convertor'))
async def convertor1(message:Message,state:FSMContext):
    await state.set_state(States.name_state)
    await message.answer('Выберите нижеследующее',reply_markup=ReplyKeyboardMarkup(keyboard=[[KeyboardButton(text='Доллар'),KeyboardButton(text='Евро'),KeyboardButton(text='Рубль')]],resize_keyboard=True))
@router.message(States.name_state,F.text.casefold()=='доллар')
async def dollar_states(message:Message,state:FSMContext):
    await state.set_state(States.dollar_state)
    await message.answer('Напишите количество конвертируемых долларов',reply_markup=ReplyKeyboardRemove())
@router.message(States.name_state,F.text.casefold()=='евро')
async def evro_states(message:Message,state:FSMContext):
    await state.set_state(States.evro_state)
    await message.answer('Напишите количество конвертируемых евро',reply_markup=ReplyKeyboardRemove())
@router.message(States.name_state,F.text.casefold()=='рубль')
async def rubl_states(message:Message,state:FSMContext):
    await state.set_state(States.rubl_state)
    await message.answer('Напишите количество конвертируемых рублей',reply_markup=ReplyKeyboardRemove())
@router.message(States.name_state)
async def error_name(message:Message):
    await message.answer('Вы не выбрали выберите нормально!')
@router.message(States.dollar_state,F.text.isdigit())
async def dollar(message:Message,state:FSMContext):
    a = requests.get('https://cbu.uz/ru/arkhiv-kursov-valyut/json/')
    b = a.json()
    dollar = b[0]['Rate']
    await state.clear()
    await message.answer(f'{num(float(dollar)*int(message.text))} сум',reply_markup=ReplyKeyboardRemove())
@router.message(States.evro_state,F.text.isdigit())
async def dollar(message:Message,state:FSMContext):
    a = requests.get('https://cbu.uz/ru/arkhiv-kursov-valyut/json/')
    b = a.json()
    evro = b[1]['Rate']
    await state.clear()
    await message.answer(f'{num(float(evro)*int(message.text))} сум',reply_markup=ReplyKeyboardRemove())
@router.message(States.rubl_state,F.text.isdigit())
async def dollar(message:Message,state:FSMContext):
    a = requests.get('https://cbu.uz/ru/arkhiv-kursov-valyut/json/')
    b = a.json()
    rubl = b[2]['Rate']
    await state.clear()
    await message.answer(f'{num(float(rubl)*int(message.text))} сум',reply_markup=ReplyKeyboardRemove())
@router.message(States.dollar_state)
async def error_conv(message:Message):
    await message.answer('Напишите число или цифру не что то другое',reply_markup=ReplyKeyboardRemove())
@router.message(States.evro_state)
async def error_conv(message:Message):
    await message.answer('Напишите число или цифру не что то другое',reply_markup=ReplyKeyboardRemove())
@router.message(States.rubl_state)
async def error_conv(message:Message):
    await message.answer('Напишите число или цифру не что то другое',reply_markup=ReplyKeyboardRemove())




