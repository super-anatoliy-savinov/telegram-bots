# import asyncio
# import logging
# import sys
# from typing import Any,Dict
# from aiogram import Bot,Dispatcher,F,Router,html
# from aiogram.client.default import DefaultBotProperties
# from aiogram.enums import ParseMode
# from aiogram.filters import Command,CommandStart
# from aiogram.fsm.context import FSMContext
# from aiogram.fsm.state import StatesGroup,State
# from aiogram.types import (KeyboardButton,Message,ReplyKeyboardMarkup,ReplyKeyboardRemove)
# token="8180330555:AAFzTboJrhtmhaOgHckUTPNxwhWMeUIJZnk"
# form_router=Router()
# class Form(StatesGroup):
#     name=State()
#     like_bots=State()
#     language=State()
# @form_router.message(CommandStart())                #/start command
# async def cmd_start(message:Message,state:FSMContext)->None:
#     await state.set_state(Form.name)
#     await message.answer('Hi there! Whats your name?',reply_markup=ReplyKeyboardRemove())
# @form_router.message(Command('cancel'))             #отмена действий
# @form_router.message(F.text.casefold()=='cancel')
# async def cancel_handler(message:Message,state:FSMContext)->None:
#     current_state=await state.get_state()
#     if current_state is None:
#         return
#     logging.info('Cancelling state %r',current_state)
#     await state.clear()
#     await message.answer('Cancelled.',reply_markup=ReplyKeyboardRemove())
# @form_router.message(Form.name)                         #Если напишешь имя перенесет сюда и спросит ты любишь писать ботов да или нет
# async def process_name(message:Message,state:FSMContext)->None:
#     await state.update_data(name=message.text)
#     await state.set_state(Form.like_bots)
#     await message.answer(f'Nice to meet you,{html.quote(message.text)}!\nDid you like to write bots?',reply_markup=ReplyKeyboardMarkup(keyboard=[[KeyboardButton(text='Yes'),KeyboardButton(text='No')]],resize_keyboard=True))
# @form_router.message(Form.like_bots,F.text.casefold()=='no')                #Если не любишь писать ботов
# async def process_dont_like_write_bots(message:Message,state:FSMContext)->None:
#     data=await state.get_data()
#     await state.clear()
#     await message.answer('Not bad not terrible.\nSee you soon.',reply_markup=ReplyKeyboardRemove(),)
#     await show_summary(message=message,data=data,positive=False)
# @form_router.message(Form.like_bots,F.text.casefold()=='yes')           #Если любишь писать ботов
# async def process_like_write_bots(message:Message,state:FSMContext)->None:
#     await state.set_state(Form.language)
#     await message.reply('Cool!Im too!\nWhat programming language did you use for it?',reply_markup=ReplyKeyboardRemove())
# @form_router.message(Form.like_bots)
# async def process_unknown_write_bots(message:Message)->None:            #если написал что то другое а не да или нет
#     await message.reply('I dont understand you : ('')')
# @form_router.message(Form.language)             #Если да то на каком языке програмирования любишь писать
# async def process_language(message:Message,state:FSMContext)->None:
#     data=await state.update_data(language=message.text)
#     await state.clear()
#     if message.text.casefold()=='python':
#         await message.reply('Python,you say?Thats the language that makes my circuits light up!')           #если python то он ответит так а если что то другое то он незнает
#     await show_summary(message=message,data=data)
# async def show_summary(message:Message,data:Dict[str,Any],positive:bool=True)->None:
#     name=data['name']
#     language=data.get('language','<something unexpected>')
#     text=f'Ill keep in mind, {html.quote(name)},'                   #отвечает даж если не нравиться и если нравиться
#     text+=(f'you like to write bots with {html.quote(language)}.'           #если нравиться писать боты
#     if positive
#     else 'you dont like to write bots,so sad...')           #если не нравиться писать боты
#     await message.answer(text=text,reply_markup=ReplyKeyboardRemove())
# logging.basicConfig(level=logging.INFO,stream=sys.stdout)
# async def main():
#     bot=Bot(token=token,default=DefaultBotProperties(parse_mode=ParseMode.HTML))
#     dp=Dispatcher()
#     dp.include_router(form_router)
#     await dp.start_polling(bot)
# if __name__=='__main__':
#     asyncio.run(main())