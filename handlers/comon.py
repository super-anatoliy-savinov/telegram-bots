from aiogram.filters.state import StateFilter
from aiogram.fsm.context import FSMContext
from aiogram.filters.command import Command
from aiogram.filters.command import CommandStart
from aiogram import F,Router
from aiogram.types import Message, InlineKeyboardButton, InlineKeyboardMarkup, ReplyKeyboardRemove

from for_questions import get_yes_no_kb
from states import DeleteCommon

router=Router()
@router.message(Command("delete"), StateFilter(None))
async def cmd_delete(message: Message, state: FSMContext):
    kb = []
    kb.append([
        InlineKeyboardButton(
            text="Выбрать ссылку",
            switch_inline_query_current_chat="links"
        )
    ])
    kb.append([
        InlineKeyboardButton(
            text="Выбрать изображение",
            switch_inline_query_current_chat="images"
        )
    ])
    await state.set_state(DeleteCommon.waiting_for_delete_start)
    await message.answer(
        text="Выберите, что хотите удалить:",
        reply_markup=InlineKeyboardMarkup(inline_keyboard=kb)
    )
@router.message(CommandStart(magic=F.args == "add"))
@router.message(Command("save"), StateFilter(None))
async def cmd_save(message: Message, state: FSMContext):
    ...
@router.message(Command(commands=["start"]))
async def cmd_start(message: Message, state: FSMContext):
    await message.answer('Вы довольны своей работой?', reply_markup=get_yes_no_kb())

@router.message(F.text.lower() == 'да')
async def answer_yes(message: Message):
    await message.answer('Это здорово!', reply_markup=ReplyKeyboardRemove())

@router.message(F.text.lower() == 'нет')
async def answer_no(message: Message):
    await message.answer('Жаль...', reply_markup=ReplyKeyboardRemove())
