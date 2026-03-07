import requests
from aiogram import Router, F
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import StatesGroup, State
from aiogram.types import Message, KeyboardButton, ReplyKeyboardMarkup, ReplyKeyboardRemove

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
class Convertor(StatesGroup):
    name_state=State()
    dollar_state=State()
    evro_state=State()
    rubl_state=State()

router_kurs=Router()

@router_kurs.message(Command('kurs'))
async def kurs(message: Message):
    try:
        a = requests.get('https://cbu.uz/ru/arkhiv-kursov-valyut/json/')
        b = a.json()
        dollar = b[0]['Rate']
        evro = b[1]['Rate']
        rubl = b[2]['Rate']
        await message.answer(f'1 Доллар == {num(dollar)} сум\n'
                         f'1 Евро == {num(evro)} сум\n'
                         f'1 Рубль == {num(rubl)} сум',reply_markup=ReplyKeyboardRemove())
    except (requests.exceptions.ConnectionError, KeyError):
        await message.answer('Что то пошло не так',reply_markup=ReplyKeyboardRemove())
@router_kurs.message(Command('convertor'))
async def convertor(message:Message,state:FSMContext):
    await state.set_state(Convertor.name_state)
    await message.answer('Выберите нижеследующее',reply_markup=ReplyKeyboardMarkup(keyboard=[[KeyboardButton(text='Доллар'),KeyboardButton(text='Евро'),KeyboardButton(text='Рубль')]],resize_keyboard=True))

@router_kurs.message(Convertor.name_state,F.text.casefold()=='доллар')
async def dollar(message:Message,state:FSMContext):
    await state.set_state(Convertor.dollar_state)
    await message.answer('Пожалуйста напишите количество из долларов которые вы хотите конвертировать в сумы!',reply_markup=ReplyKeyboardRemove())

@router_kurs.message(Convertor.name_state,F.text.casefold()=='евро')
async def evro(message:Message,state:FSMContext):
    await state.set_state(Convertor.evro_state)
    await message.answer('Пожалуйста напишите количество из евро которые вы хотите конвертировать в сумы!',reply_markup=ReplyKeyboardRemove())

@router_kurs.message(Convertor.name_state,F.text.casefold()=='рубль')
async def dollar(message:Message,state:FSMContext):
    await state.set_state(Convertor.rubl_state)
    await message.answer('Пожалуйста напишите количество из рублей которые вы хотите конвертировать в сумы!',reply_markup=ReplyKeyboardRemove())

@router_kurs.message(Convertor.name_state)
async def error(message:Message):
    await message.answer('Вы не написали валюту из выбора!Пожалуйста выберите что то из нижеследующих')

@router_kurs.message(Convertor.dollar_state,F.text.isdigit())
async def dollar_conv(message:Message,state:FSMContext):
        a = requests.get('https://cbu.uz/ru/arkhiv-kursov-valyut/json/')
        b = a.json()
        dollar = b[0]['Rate']
        await state.clear()
        await message.answer(f'{num(float(dollar)*int(message.text))} сум',reply_markup=ReplyKeyboardRemove())

@router_kurs.message(Convertor.evro_state,F.text.isdigit())
async def evro_conv(message:Message,state:FSMContext):
    a = requests.get('https://cbu.uz/ru/arkhiv-kursov-valyut/json/')
    b = a.json()
    evro = b[1]['Rate']
    await state.clear()
    await message.answer(f'{num(float(evro) * int(message.text))} сум',reply_markup=ReplyKeyboardRemove())

@router_kurs.message(Convertor.rubl_state,F.text.isdigit())
async def evro_conv(message:Message,state:FSMContext):
    a = requests.get('https://cbu.uz/ru/arkhiv-kursov-valyut/json/')
    b = a.json()
    rubl = b[2]['Rate']
    await state.clear()
    await message.answer(f'{num(float(rubl) * int(message.text))} сум',reply_markup=ReplyKeyboardRemove())

@router_kurs.message(Convertor.dollar_state)
async def error(message:Message):
    await message.answer('Пожалуйста напишите число к примеру 1,а не что то другое',reply_markup=ReplyKeyboardRemove())

@router_kurs.message(Convertor.evro_state)
async def error(message:Message):
    await message.answer('Пожалуйста напишите число к примеру 1,а не что то другое',reply_markup=ReplyKeyboardRemove())

@router_kurs.message(Convertor.rubl_state)
async def error(message:Message):
    await message.answer('Пожалуйста напишите число к примеру 1,а не что то другое',reply_markup=ReplyKeyboardRemove())