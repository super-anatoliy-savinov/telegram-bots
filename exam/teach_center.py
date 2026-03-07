from aiogram import F, Router, html
from aiogram.fsm.context import FSMContext
from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton, ReplyKeyboardRemove
from aiogram.filters import Command
from aiogram.fsm.state import StatesGroup, State
router = Router()
class Teach(StatesGroup):
    name = State()
    age = State()
    sur_name = State()
    kurs_state = State()
    long_state = State()
    contact_state = State()
@router.message(Command('registration'))
async def reg_command(message: Message, state: FSMContext):
    await state.set_state(Teach.name)
    await message.answer('Пожалуйста, введите свое имя', reply_markup=ReplyKeyboardRemove())
@router.message(Teach.name)
async def name_reg(message: Message, state: FSMContext):
    await state.update_data(name=message.text)
    await state.set_state(Teach.age)
    await message.answer('Хорошо, теперь введите свой возраст')
@router.message(Teach.age, F.text.isdigit())
async def age_reg(message: Message, state: FSMContext):
    await state.update_data(age=message.text)
    await state.set_state(Teach.sur_name)
    await message.answer('Теперь, пожалуйста, введите фамилию')
@router.message(Teach.age)
async def error_age(message: Message):
    await message.answer('Введите возраст (только цифры)!')
@router.message(Teach.sur_name)
async def sur_name_reg(message: Message, state: FSMContext):
    await state.update_data(sur_name=message.text)
    await state.set_state(Teach.kurs_state)
    kb = ReplyKeyboardMarkup(
        keyboard=[[KeyboardButton(text='Python'), KeyboardButton(text='C#'), KeyboardButton(text='C++')]],
        resize_keyboard=True
    )
    await message.answer('Выберите курс', reply_markup=kb)
@router.message(Teach.kurs_state, F.text.in_(['Python', 'C#', 'C++']))
async def select_kurs(message: Message, state: FSMContext):
    await state.update_data(kurs=message.text)
    await state.set_state(Teach.long_state)
    kb = ReplyKeyboardMarkup(
        keyboard=[[KeyboardButton(text='3'), KeyboardButton(text='6'), KeyboardButton(text='12')]],
        resize_keyboard=True
    )
    await message.answer('Хорошо, теперь выберите длительность курса (в месяцах)', reply_markup=kb)
@router.message(Teach.kurs_state)
async def error_language(message: Message):
    await message.answer('Выберите вариант из кнопок!')
@router.message(Teach.long_state, F.text.in_(['3', '6', '12']))
async def select_long(message: Message, state: FSMContext):
    await state.update_data(long=message.text)
    await state.set_state(Teach.contact_state)
    kb = ReplyKeyboardMarkup(
        keyboard=[[KeyboardButton(text='Отправить контакт', request_contact=True)]],
        resize_keyboard=True
    )
    await message.answer('Отправьте, пожалуйста, свой контакт', reply_markup=kb)
@router.message(Teach.long_state)
async def long_error(message: Message):
    await message.answer('Ошибка: выберите 3, 6 или 12 месяцев')
@router.message(Teach.contact_state, F.contact)
async def contact_handler(message: Message, state: FSMContext):
    contact_data = message.contact.phone_number
    data = await state.get_data()
    name = data.get('name')
    age = data.get('age')
    sur_name = data.get('sur_name')
    kurs = data.get('kurs')
    long_val = data.get('long')
    await state.clear()
    await message.answer(
        f'Спасибо! Регистрация успешно завершена.\n\n'
        f'👤 <b>Профиль:</b> {html.quote(sur_name)} {html.quote(name)}, {html.quote(age)} лет\n'
        f'📚 <b>Курс:</b> {html.quote(kurs)} ({html.quote(long_val)} мес.)\n'
        f'📞 <b>Телефон:</b> {html.quote(contact_data)}',
        reply_markup=ReplyKeyboardRemove(),
        parse_mode="HTML"
    )
@router.message(Teach.contact_state)
async def contact_error(message: Message):
    await message.answer('Пожалуйста, нажмите на кнопку "Отправить контакт"')