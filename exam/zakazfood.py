from aiogram import Router, F
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import StatesGroup, State
from aiogram.types import Message, ReplyKeyboardRemove, ReplyKeyboardMarkup, KeyboardButton
from keyboards.simple_row import make_row_keyboard

router = Router()
admin_id=7590637393
available_food_names = ['Суши🍣', 'Спагетти🍝', 'Буррито🌯']
available_food_sizes = ['Маленькую', 'Среднюю', 'Большую']
available_drink_names = ['Кока кола🥤', 'Пепси🥤', 'Милкшейк🧋']
available_drink_sizes = ['Маленький', 'Средний', 'Большой']

class OrderFood(StatesGroup):
    choosing_food_name = State()
    drinkers = State()
    choosing_food_sizes = State()
    choosing_drink_name = State()
    choosing_drink_sizes = State()
    end_order = State()
    end_order2 = State()
    end_order3 = State()
    end_order4 = State()
    choosing_drink_count = State()
    choosing_food_count = State()
@router.message(Command('food'))
async def cmd_food(message: Message, state: FSMContext):
    await message.answer(text='Выберите блюдо:', reply_markup=make_row_keyboard(available_food_names))
    await state.set_state(OrderFood.choosing_food_name)
@router.message(OrderFood.choosing_food_name, F.text.in_(available_food_names))
async def food_chosen(message: Message, state: FSMContext):
    await state.update_data(chosen_food=message.text)
    await message.answer(text='Спасибо. Теперь выберите размер порции:', reply_markup=make_row_keyboard(available_food_sizes))
    await state.set_state(OrderFood.choosing_food_sizes)
@router.message(OrderFood.choosing_food_sizes, F.text.in_(available_food_sizes))
async def food_size_chosen(message: Message, state: FSMContext):
    await state.update_data(size_food=message.text)
    await message.answer(text='Введите количество (числом):', reply_markup=ReplyKeyboardRemove())
    await state.set_state(OrderFood.choosing_food_count)
@router.message(OrderFood.choosing_food_count, F.text.isdigit())
async def food_count_chosen(message: Message, state: FSMContext):
    await state.update_data(count_food=message.text)
    user_data = await state.get_data()
    await message.answer(
        text=f"Вы выбрали: {user_data['chosen_food']} ({user_data['size_food']}) — {message.text} шт.",
        reply_markup=ReplyKeyboardMarkup(keyboard=[
            [KeyboardButton(text='Заказать напиток'), KeyboardButton(text='Закончить заказ')]
        ], resize_keyboard=True),
        parse_mode='HTML'
    )
    await state.set_state(OrderFood.end_order)
@router.message(OrderFood.choosing_food_count)
async def food_count_chosen_incorrectly(message: Message):
    await message.answer('Введите числом!!!')

@router.message(OrderFood.end_order, F.text.casefold() == 'заказать напиток')
async def drinker(message: Message, state: FSMContext):
    await message.answer(text='Выберите напиток:', reply_markup=make_row_keyboard(available_drink_names))
    await state.set_state(OrderFood.choosing_drink_name)
@router.message(OrderFood.choosing_drink_name, F.text.in_(available_drink_names))
async def drink_chosen(message: Message, state: FSMContext):
    await state.update_data(chosen_drink=message.text)
    await message.answer(text='Выберите размер напитка:', reply_markup=make_row_keyboard(available_drink_sizes))
    await state.set_state(OrderFood.choosing_drink_sizes)

@router.message(OrderFood.choosing_drink_sizes, F.text.in_(available_drink_sizes))
async def drink_size_chosen(message: Message, state: FSMContext):
    await state.update_data(size_drink=message.text)
    await message.answer(text='Введите количество напитков (числом):', reply_markup=ReplyKeyboardRemove())
    await state.set_state(OrderFood.choosing_drink_count)

@router.message(OrderFood.choosing_drink_count, F.text.isdigit())
async def drink_count_chosen(message: Message, state: FSMContext):
    await state.update_data(count_drink=message.text)
    user_data = await state.get_data()
    await message.answer(
        text=f"Напиток: {user_data['chosen_drink']} ({user_data['size_drink']}) — {message.text} шт.",
        reply_markup=ReplyKeyboardMarkup(keyboard=[[KeyboardButton(text='Закончить заказ')]], resize_keyboard=True),
        parse_mode='HTML'
    )
    await state.set_state(OrderFood.end_order3)
@router.message(OrderFood.end_order, F.text.casefold() == 'закончить заказ')
async def end_order_without_drink(message: Message, state: FSMContext):
    await state.set_state(OrderFood.end_order2)
    await message.answer('Поделитесь контактом', reply_markup=ReplyKeyboardMarkup(
        keyboard=[[KeyboardButton(text='Запросить контакт', request_contact=True)]], resize_keyboard=True))
@router.message(OrderFood.end_order3, F.text.casefold() == 'закончить заказ')
async def end_order_with_drink(message: Message, state: FSMContext):
    await state.set_state(OrderFood.end_order4)
    await message.answer('Поделитесь контактом', reply_markup=ReplyKeyboardMarkup(
        keyboard=[[KeyboardButton(text='Запросить контакт', request_contact=True)]], resize_keyboard=True))
@router.message(OrderFood.end_order2, F.contact)
async def final_no_drink(message: Message, state: FSMContext):
    data = await state.get_data()
    summary = f"{data['chosen_food']} ({data['size_food']}) x{data['count_food']}"
    await message.answer(f"Заказ принят! {summary}", reply_markup=ReplyKeyboardRemove())

    admin_text = (f"🔔 <b>Новый заказ!</b>\n\n"
                  f"🍔 Еда: {summary}\n"
                  f"📞 Контакт: {message.contact.phone_number}")
    await message.bot.send_message(admin_id, admin_text, parse_mode='HTML')
    await state.clear()


@router.message(OrderFood.end_order4, F.contact)
async def final_with_drink(message: Message, state: FSMContext):
    data = await state.get_data()
    food_sum = f"{data['chosen_food']} ({data['size_food']}) x{data.get('count_food', 1)}"
    drink_sum = f"{data['chosen_drink']} ({data['size_drink']}) x{data.get('count_drink', 1)}"
    await message.answer(f"Заказ: {food_sum} и {drink_sum}", reply_markup=ReplyKeyboardRemove())
    admin_text = (f"🔔 <b>Новый заказ!</b>\n\n"
                  f"🍔 Еда: {food_sum}\n"
                  f"🥤 Напиток: {drink_sum}\n"
                  f"📞 Контакт: {message.contact.phone_number}")
    await message.bot.send_message(admin_id, admin_text, parse_mode='HTML')
    await state.clear()
@router.message(OrderFood.end_order4)
async def incorrecting(message:Message):
    await message.answer('Поделись контактом!')
@router.message(OrderFood.end_order)
async def drinkerss(message: Message):
    await message.answer('Я вас не понял')
@router.message(OrderFood.end_order3)
async def drinkersss(message: Message):
    await message.answer('Я вас не понял')
@router.message(OrderFood.end_order2)
async def incorrectlying(message:Message):
    await message.answer('Поделись контактом!')
@router.message(Command('cancel'))
async def cancel111(message:Message,state:FSMContext):
    await message.answer('Действие отменено',reply_markup=ReplyKeyboardRemove())
    await state.clear()