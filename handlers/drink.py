from aiogram import Router,F
from aiogram import Router,F
from aiogram.filters import Command,StateFilter
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import StatesGroup,State
from aiogram.types import Message,ReplyKeyboardRemove
from keyboards.simple_row import make_row_keyboard
router=Router()
available_food_names=['Суши','Спагетти','Хачапури']
available_food_sizes=['Маленькую','Среднюю','Большую']
class OrderFood(StatesGroup):
    choosing_food_name=State()
    choosing_food_sizes=State()
@router.message(Command('food'))
async def cmd_food(message:Message,state:FSMContext):
    await message.answer(text='Выберите блюдо:',reply_markup=make_row_keyboard(available_food_names))
    await state.set_state(OrderFood.choosing_food_name)
@router.message(OrderFood.choosing_food_name,F.text.in_(available_food_names))
async def food_chosen(message:Message,state:FSMContext):
    await state.update_data(chosen_food=message.text.lower())
    await message.answer(text='Спасибо. Теперь,пожалуйста,выберите размер порции:',reply_markup=make_row_keyboard(available_food_sizes))
    await state.set_state(OrderFood.choosing_food_sizes)
@router.message(StateFilter('OrderFood:choosing_food_name'))
async def food_chosen_incorrectly(message:Message):
    await message.answer(text='Я не знаю такого блюда.\n\n'
                              'Пожалуйста,выберите одно из названий списка ниже:',reply_markup=make_row_keyboard(available_food_names))
@router.message(OrderFood.choosing_food_sizes,F.text.in_(available_food_sizes))
async def food_size_chosen(message:Message,state:FSMContext):
    user_data=await state.get_data()
    await message.answer(text=f'Вы выбрали {message.text.lower()} порцию {user_data['chosen_food']}.\n'
                              f'Попробуйте теперь заказать напитки:/drinks',reply_markup=ReplyKeyboardRemove())
    await state.clear()
@router.message(OrderFood.choosing_food_sizes)
async def food_size_chosen_incorrectly(message:Message):
    await message.answer(text='Я не знаю такого размера порции.\n\n'
                              'Пожалуйста,выберите один из вариантов из списка ниже:',reply_markup=make_row_keyboard(available_food_sizes))

from aiogram.types import Message,ReplyKeyboardRemove

router=Router()
available_drink_names=['Кока кола','Пепси','Милкшейк']
available_drink_sizes=['Маленький','Средний','Большой']
class OrderFood(StatesGroup):
    choosing_drink_name=State()
    choosing_drink_sizes=State()
@router.message(Command('drink'))
async def cmd_food(message:Message,state:FSMContext):
    await message.answer(text='Выберите напиток:',reply_markup=make_row_keyboard(available_drink_names))
    await state.set_state(OrderFood.choosing_drink_name)
@router.message(OrderFood.choosing_drink_name,F.text.in_(available_drink_names))
async def food_chosen(message:Message,state:FSMContext):
    await state.update_data(chosen_food=message.text.lower())
    await message.answer(text='Спасибо. Теперь,пожалуйста,выберите размер напитка:',reply_markup=make_row_keyboard(available_drink_sizes))
    await state.set_state(OrderFood.choosing_drink_sizes)
@router.message(StateFilter('OrderFood:choosing_drink_name'))
async def food_chosen_incorrectly(message:Message):
    await message.answer(text='Я не знаю такой напиток.\n\n'
                              'Пожалуйста,выберите один из названий списка ниже:',reply_markup=make_row_keyboard(available_drink_names))
@router.message(OrderFood.choosing_drink_sizes,F.text.in_(available_drink_sizes))
async def food_size_chosen(message:Message,state:FSMContext):
    user_data=await state.get_data()
    await message.answer(text=f'Вы выбрали {message.text.lower()} порцию {user_data['chosen_food']}.\n',reply_markup=ReplyKeyboardRemove())
    await state.clear()
@router.message(OrderFood.choosing_drink_sizes)
async def food_size_chosen_incorrectly(message:Message):
    await message.answer(text='Я не знаю такой размер напитка.\n\n'
                              'Пожалуйста,выберите один из вариантов из списка ниже:',reply_markup=make_row_keyboard(available_drink_sizes))
