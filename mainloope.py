import asyncio
import logging
import re
from random import randint
from aiogram import Bot,Dispatcher,types
from aiogram.filters import CommandObject,CommandStart
from aiogram.filters.command import Command
from datetime import datetime
from aiogram.enums.dice_emoji import DiceEmoji
from config_reader import config
from aiogram import F,Router
from aiogram.types import Message, CallbackQuery,ReplyKeyboardRemove
from aiogram.enums import ParseMode
from aiogram.utils.formatting import Text,Bold
from aiogram.utils.formatting import (as_list,as_marked_section,as_key_value,HashTag)
from aiogram import html
from aiogram.types import FSInputFile,URLInputFile,BufferedInputFile
from aiogram.utils.media_group import MediaGroupBuilder
from aiogram.utils.markdown import hide_link
from aiogram.utils.keyboard import ReplyKeyboardBuilder
from aiogram.utils.keyboard import InlineKeyboardBuilder
from contextlib import suppress
from aiogram.exceptions import TelegramBadRequest
from typing import Optional
from aiogram.filters.callback_data import CallbackData
from aiogram.utils.callback_answer import CallbackAnswerMiddleware
from aiogram.utils.callback_answer import CallbackAnswer
from aiogram.types import ReplyKeyboardMarkup
from for_questions import get_yes_no_kb
from handlers import questions, different_types, filmil, group_games, F_photo, middlewareinternalid, in_pm, \
    bot_in_group, admin_changes_in_group, event_in_group, ordering_food, common, drink, inline_mode, save_text, \
    save_images,  comon
from random import choice
import sys
from aiogram.filters import MagicData,CommandStart
from typing import Callable,Dict,Any,Awaitable
from aiogram import BaseMiddleware
from aiogram.types import TelegramObject
from aiogram.filters.chat_member_updated import ChatMemberUpdatedFilter,JOIN_TRANSITION
from aiogram.dispatcher.flags import get_flag
from aiogram.utils.chat_action import ChatActionSender
from aiogram.fsm.storage.memory import MemoryStorage
from aiogram.fsm.strategy import FSMStrategy
from filters import __init__,chat_type,find_usernames,text_has_link
import asyncio
import uuid
from aiogram import Bot, Dispatcher, F, types
from aiogram.types import InlineQuery, InlineQueryResultArticle, \
    InputTextMessageContent, InlineQueryResultPhoto
import asyncio
import uuid
from aiogram import Bot, Dispatcher, F, Router
from aiogram.filters import Command, CommandStart
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import StatesGroup, State
from aiogram.types import (
    Message, InlineQuery, InlineQueryResultArticle,
    InputTextMessageContent, InlineQueryResultPhoto,ChosenInlineResult)
#1
# logging.basicConfig(level=logging.INFO)
# bot=Bot(token='8180330555:AAHUUKpbichVQjk4PlnOuG9t9SlDdMEeuzE')
# dp=Dispatcher()
# @dp.message(Command('start'))
# async def cmd_start(message: types.Message):
#     await message.answer('Hello!')
# async def main():
#     await dp.start_polling(bot)
# if __name__=='__main__':
#     asyncio.run(main())



#2
# import asyncio
# import logging
# from aiogram import Bot,Dispatcher,types
# from aiogram.filters.command import Command
# logging.basicConfig(level=logging.INFO)
# bot=Bot(token='8180330555:AAGBUt8iqaeqfznZm85mhrcRboDG8M_6gzo')
# dp=Dispatcher()
# @dp.message(Command('start'))
# async def cmd_start(message: types.Message):
#     await message.answer('Hello!')
# @dp.message(Command('test1'))
# async def cmd_test1(message:types.Message):
#     await message.reply('Test1')
# @dp.message(Command('test2'))
# async def cmd_test2(message:types.Message):
#     await message.reply('Test2')
#
# async def main():
#     await dp.start_polling(bot)
#
# if __name__=='__main__':
#     asyncio.run(main())



#3
# import asyncio
# import logging
# from aiogram import Bot,Dispatcher,types
# from aiogram.filters.command import Command
# logging.basicConfig(level=logging.INFO)
# bot=Bot(token='8180330555:AAGBUt8iqaeqfznZm85mhrcRboDG8M_6gzo')
# dp=Dispatcher()
# @dp.message(Command('start'))
# async def cmd_start(message: types.Message):
#     await message.answer('Hello!')
# @dp.message(Command('answer'))
# async def cmd_answer(message:types.Message):
#     await message.answer('Это простой ответ')
# @dp.message(Command('reply'))
# async def cmd_reply(message:types.Message):
#     await message.reply('Это ответ с "ответом"')
# async def main():
#     await dp.start_polling(bot)
# if __name__=='__main__':
#     asyncio.run(main())



#4
# import asyncio
# import logging
# from aiogram import Bot,Dispatcher,types
# from aiogram.filters.command import Command
# from aiogram.enums.dice_emoji import DiceEmoji
# logging.basicConfig(level=logging.INFO)
# bot=Bot(token='8180330555:AAGBUt8iqaeqfznZm85mhrcRboDG8M_6gzo')
# dp=Dispatcher()
# @dp.message(Command('start'))
# async def cmd_start(message: types.Message):
#     await message.answer('Hello!')
# @dp.message(Command('dice'))
# async def cmd_dice(message:types.Message,bot:Bot):
#     await bot.send_dice(-100123456789,emoji=DiceEmoji.DICE)
# async def main():
#     await dp.start_polling(bot)
# if __name__=='__main__':
#     asyncio.run(main())



#5
# import asyncio
# import logging
# from aiogram import Bot,Dispatcher,types
# from aiogram.filters.command import Command
# from datetime import datetime
# logging.basicConfig(level=logging.INFO)
# bot=Bot(token='8180330555:AAGBUt8iqaeqfznZm85mhrcRboDG8M_6gzo')
# dp=Dispatcher()
# dp['started_at']=datetime.now().strftime('%Y-%m-%d %H:%M')
#
# @dp.message(Command('start'))
# async def cmd_start(message: types.Message):
#     await message.answer('Hello!')
# @dp.message(Command('add_to_list'))
# async def cmd_add_to_list(message:types.Message,mylist:list[int]):
#     await dp.start_polling(bot,mylist=[1,2,3])
#     mylist.append(7)
#     await message.answer('Добавлено число 7')
# @dp.message(Command('show_list'))
# async def cmd_show_list(message:types.Message,mylist:list[int]):
#     await message.answer(f'Ваш список: {mylist}')
# @dp.message(Command('info'))
# async def cmd_info(message:types.Message,started_at:str):
#     await message.answer(f'Бот запущен: {started_at}')
# async def main():
#     await dp.start_polling(bot)
#
# if __name__=='__main__':
#     asyncio.run(main())



#6
# import asyncio
# import logging
# from aiogram import Bot,Dispatcher,types
# from aiogram.filters.command import Command
# from config_reader import config
# bot=Bot(token=config.bot_token.get_secret_value())



#7
# logging.basicConfig(level=logging.INFO)
# bot=Bot(token='8180330555:AAGBUt8iqaeqfznZm85mhrcRboDG8M_6gzo')
# dp=Dispatcher()
# @dp.message(Command('start'))
# async def cmd_start(message: types.Message):
#     await message.answer('Hello!')
# @dp.message(F.text,Command('test'))
# async def any_message(message:Message):
#     await message.answer('Сообщение с <u>HTML-разметкой</u>',parse_mode='HTML')
#     await message.answer('Сообщение без <s>какой-либо разметки</s>',parse_mode="HTML")
# async def main():
#     await dp.start_polling(bot)
# if __name__=='__main__':
#     asyncio.run(main())



#8
# logging.basicConfig(level=logging.INFO)
# bot=Bot(token='8180330555:AAGBUt8iqaeqfznZm85mhrcRboDG8M_6gzo')
# dp=Dispatcher()
# @dp.message(Command('start'))
# async def cmd_start(message: types.Message):
#     await message.answer('Hello!')
# @dp.message(Command('hello'))
# async def cmd_hello(message:Message):
#     # await message.answer(f'Hello,<b>{html.bold(html.quote(message.from_user.full_name))}</b>',parse_mode=ParseMode.HTML)
#     # или
#     content=Text('Hello, ',Bold(message.from_user.full_name))
#     await message.answer(**content.as_kwargs())
# async def main():
#     await dp.start_polling(bot)
# if __name__=='__main__':
#     asyncio.run(main())



#9
# logging.basicConfig(level=logging.INFO)
# bot=Bot(token='8180330555:AAGBUt8iqaeqfznZm85mhrcRboDG8M_6gzo')
# dp=Dispatcher()
# @dp.message(Command('start'))
# async def cmd_start(message: types.Message):
#     await message.answer('Hello!')
# @dp.message(Command('advanced_example'))
# async def cmd_advanced_example(message:Message):
#     content=as_list(as_marked_section(Bold('Success:'),'Test 1','Test 2','Test 3','Test 4',marker='☑️'),as_marked_section(Bold('Summary: '),as_key_value('Total',4),as_key_value('Success',3),as_key_value('Failed',1),marker=''),as_marked_section(Bold('Failed: '),'Test2',marker='❌'),HashTag('#test'),sep='\n\n'
#                     )
#     await message.answer(**content.as_kwargs())
# async def main():
#     await dp.start_polling(bot)
# if __name__=='__main__':
#     asyncio.run(main())



#10
# logging.basicConfig(level=logging.INFO)
# bot=Bot(token='8180330555:AAGBUt8iqaeqfznZm85mhrcRboDG8M_6gzo')
# dp=Dispatcher()
# @dp.message(Command('start'))
# async def cmd_start(message: types.Message):
#     await message.answer('Hello!')
# @dp.message(F.text)
# async def echo_with_time(message:Message):
#     time_now=datetime.now().strftime('%H:%M')
#     added_text=html.underline(f'Созданно в {time_now}')
#     await message.answer(f'{message.html_text}\n\n{added_text}',parse_mode='HTML')
# async def main():
#     await dp.start_polling(bot)
# if __name__=='__main__':
#     asyncio.run(main())



#11
# logging.basicConfig(level=logging.INFO)
# bot=Bot(token='8180330555:AAGBUt8iqaeqfznZm85mhrcRboDG8M_6gzo')
# dp=Dispatcher()
# @dp.message(Command('start'))
# async def cmd_start(message: types.Message):
#     await message.answer('Hello!')
# @dp.message(F.text)
# async def extract_data(message:Message):
#     data={'url':'N/A','email':'N/A','code':'N/A'}
#     entities=message.entities or []
#     for item in entities:
#         if item.type in data.keys():
#             data[item.type]=item.extract_from(message.text)
#     await message.reply('Вот что я нашел:\n'
#                         f'URL:{html.quote(data['url'])}\n'
#                         f'E-mail:{html.quote(data['email'])}\n'
#                         f'Пароль:{html.quote(data['code'])}')
# async def main():
#     await dp.start_polling(bot)
# if __name__=='__main__':
#     asyncio.run(main())



#12
# logging.basicConfig(level=logging.INFO)
# bot=Bot(token='8180330555:AAGBUt8iqaeqfznZm85mhrcRboDG8M_6gzo')
# dp=Dispatcher()
# @dp.message(Command('start'))
# async def cmd_start(message: types.Message):
#     await message.answer('Hello!')
# @dp.message(Command('settimer'))
# async def cmd_settimer(message:Message,command:CommandObject):
#     if command.args is None:
#         await message.answer('Ошибка:не переданы аргументы')
#         return
#     try:
#         delay_time,text_to_send=command.args.split(' ',maxsplit=1)
#     except ValueError:
#         await message.answer('Ошибка:неправильный формат команды.Пример:\n'
#                              '/settimer <time> <message>')
#         return
#     await message.answer('Таймер добавлен!\n'
#                          f'Время:{delay_time}\n'
#                          f'Текст:{text_to_send}')
# async def main():
#     await dp.start_polling(bot)
# if __name__=='__main__':
#     asyncio.run(main())



#13
# logging.basicConfig(level=logging.INFO)
# bot=Bot(token='8180330555:AAGBUt8iqaeqfznZm85mhrcRboDG8M_6gzo')
# dp=Dispatcher()
# @dp.message(Command('start'))
# async def cmd_start(message: types.Message):
#     await message.answer('Hello!')
# @dp.message(Command('custom1',prefix='%'))
# async def cmd_custom1(message:Message):
#     await message.answer('Вижу команду!')
# @dp.message(Command('custom2',prefix='/!'))
# async def cmd_custom2(message:Message):
#     await message.answer('И эту тоже вижу!')
# async def main():
#     await dp.start_polling(bot)
# if __name__=='__main__':
#     asyncio.run(main())



#14
# logging.basicConfig(level=logging.INFO)
# bot=Bot(token='8180330555:AAGBUt8iqaeqfznZm85mhrcRboDG8M_6gzo')
# dp=Dispatcher()
# @dp.message(Command('start'))
# async def cmd_start(message: types.Message):
#     await message.answer('Hello!')
# @dp.message(Command('help'))
# @dp.message(CommandStart(deep_link=True,magic=F.args=='help'))
# async def cmd_start_help(message:Message):
#     await message.answer('Это сообщение со справкой')
# @dp.message(CommandStart(deep_link=True,magic=F.args.regexp(re.compile(r'book_(\d+)'))))
# async def cmd_start_book(message:Message,command:CommandObject):
#     book_number=command.args.split('_')[1]
#     await message.answer(f'Sending book №{book_number}')
# async def main():
#     await dp.start_polling(bot)
# if __name__=='__main__':
#     asyncio.run(main())



#15
# logging.basicConfig(level=logging.INFO)
# bot=Bot(token='8180330555:AAGBUt8iqaeqfznZm85mhrcRboDG8M_6gzo')
# dp=Dispatcher()
# @dp.message(Command('start'))
# async def cmd_start(message: types.Message):
#     await message.answer('Hello!')
# @dp.message(Command('images'))
# async def upload_photo(message:Message):
#     file_ids=[]
#     with open('buffer_emulation.jpg','rb') as image_from_buffer:
#         result=await message.answer_photo(BufferedInputFile(image_from_buffer.read(),filename='image from buffer.jpg'),caption='Изображение из буфера')
#         file_ids.append(result.photo[-1].file_id)
#     image_from_pc=FSInputFile('image_from_pc.jpg')
#     result=await message.answer_photo(image_from_pc,caption='Изображение из файла на компьютере')
#     file_ids.append(result.photo[-1].file_id)
#     image_from_url=URLInputFile('https://picsum.photos/seed/groosha/400/300')
#     result=await message.answer_photo(image_from_url,caption='Изображение по ссылке')
#     file_ids.append(result.photo[-1].file_id)
#     await message.answer('Отправленные файлы:\n'+'\n'.join(file_ids))
# async def main():
#     await dp.start_polling(bot)
# if __name__=='__main__':
#     asyncio.run(main())



#16
# logging.basicConfig(level=logging.INFO)
# bot=Bot(token='8180330555:AAGBUt8iqaeqfznZm85mhrcRboDG8M_6gzo')
# dp=Dispatcher()
# @dp.message(Command('start'))
# async def cmd_start(message: types.Message):
#     await message.answer('Hello!')
# @dp.message(F.photo)
# async def download_photo(message:Message,bot: Bot):
#     await bot.download(message.photo[-1],destination=f'C:/Users/user/PycharmProjects/TELEGARME_BOTE{message.photo[-1].file_id}.webp')
# @dp.message(F.sticker)
# async def download_sticker(message:Message,bot:Bot):
#     await bot.download(message.sticker,destination=f'C:/Users/user/PycharmProjects/TELEGARME_BOTE{message.sticker.file_id}.webp')
# async def main():
#     await dp.start_polling(bot)
# if __name__=='__main__':
#     asyncio.run(main())



#17
# logging.basicConfig(level=logging.INFO)
# bot=Bot(token='8180330555:AAHUUKpbichVQjk4PlnOuG9t9SlDdMEeuzE')
# dp=Dispatcher()
# @dp.message(Command('start'))
# async def cmd_start(message: types.Message):
#     await message.answer('Hello!')
# @dp.message(Command('album'))
# async def cmd_album(message:Message):
#     album_builder=MediaGroupBuilder(caption='Общая подпись для будущего альбома')
#     album_builder.add(type='photo',media=FSInputFile('Kaktus.png.png'))
#     album_builder.add_photo(media='https://akspic.ru/image/178884-iphone_16_pro-chernyj_titan-art-yabloko-astronomicheskij_obekt#google_vignette')
#     album_builder.add_photo(media='https://www.goodfon.ru/mood/wallpaper-download-1920x1080-smailiki-zheltye-shary-ulybki.html')
#     await message.answer_media_group(media=album_builder.build())
# async def main():
#     await dp.start_polling(bot)
# if __name__=='__main__':
#     asyncio.run(main())



#18
# logging.basicConfig(level=logging.INFO)
# bot=Bot(token='8180330555:AAHUUKpbichVQjk4PlnOuG9t9SlDdMEeuzE')
# dp=Dispatcher()
# @dp.message(Command('start'))
# async def cmd_start(message: types.Message):
#     await message.answer('Hello!')
# @dp.message(F.new_chat_members)
# async def somebody_added(message:Message):
#     for user in message.new_chat_members:
#         await message.reply(f'Привет,{user.full_name}')
# async def main():
#     await dp.start_polling(bot)
# if __name__=='__main__':
#     asyncio.run(main())


#19
# logging.basicConfig(level=logging.INFO)
# bot=Bot(token='8180330555:AAHUUKpbichVQjk4PlnOuG9t9SlDdMEeuzE')
# dp=Dispatcher()
# @dp.message(Command('start'))
# async def cmd_start(message: types.Message):
#     await message.answer('Hello!')
# @dp.message(Command('hidden_link'))
# async def cmd_hidden_link(message:Message):
#     await message.answer(f'{hide_link('https://telegra.ph/file/562a512448876923e28c3.png')}'
#                          f'Документация Telegram:*существует*\n'
#                          f'Груша:')
#
# async def main():
#     await dp.start_polling(bot)
# if __name__=='__main__':
#     asyncio.run(main())


#20
# logging.basicConfig(level=logging.INFO)
# bot=Bot(token='8180330555:AAHUUKpbichVQjk4PlnOuG9t9SlDdMEeuzE')
# dp=Dispatcher()
# @dp.message(Command('start'))
# async def cmd_start(message: types.Message):
#     await message.answer('Hello!')
# @dp.message(Command('start1'))
# async def cmd_start1(message:types.Message):
#     kb=[[types.KeyboardButton(text='С пюрешкой')],[types.KeyboardButton(text='Без пюрешки')]]
#     keyboard=types.ReplyKeyboardMarkup(keyboard=kb,resize_keyboard=True,input_field_placeholder='Выберите способ подачи')
#     await message.answer('Как подавать котлеты?',reply_markup=keyboard)
# async def main():
#     await dp.start_polling(bot)
# if __name__=='__main__':
#     asyncio.run(main())


#21
# logging.basicConfig(level=logging.INFO)
# bot=Bot(token='8180330555:AAHUUKpbichVQjk4PlnOuG9t9SlDdMEeuzE')
# dp=Dispatcher()
# @dp.message(Command('start'))
# async def cmd_start(message: types.Message):
#     await message.answer('Hello!')
# @dp.message(Command('start1'))
# async def cmd_start1(message:types.Message):
#     kb=[[types.KeyboardButton(text='С пюрешкой')],[types.KeyboardButton(text='Без пюрешки')]]
#     keyboard=types.ReplyKeyboardMarkup(keyboard=kb,resize_keyboard=True,input_field_placeholder='Выберите способ подачи')
#     await message.answer('Как подавать котлеты?',reply_markup=keyboard)
# @dp.message(F.text.lower()=='с пюрешкой')
# async def with_puree(message:types.Message):
#     await message.reply(f'{hide_link('https://png.klev.club/uploads/posts/2024-06/png-klev-club-s8nw-p-kotleta-s-pyure-png-27.png')}'
#                         f'Отличный выбор')
# @dp.message(F.text.lower()=='без пюрешки')
# async def without_puree(message:types.Message):
#     await message.reply('Так невкусно!')
# async def main():
#     await dp.start_polling(bot)
# if __name__=='__main__':
#     asyncio.run(main())


#22
# logging.basicConfig(level=logging.INFO)
# bot=Bot(token='8180330555:AAHUUKpbichVQjk4PlnOuG9t9SlDdMEeuzE')
# dp=Dispatcher()
# @dp.message(Command('start'))
# async def cmd_start(message: types.Message):
#     await message.answer('Hello!')
# @dp.message(Command('reply_builder'))
# async def reply_builder(message:types.Message):
#     builder=ReplyKeyboardBuilder()
#     for i in range(1,17):
#         builder.add(types.KeyboardButton(text=str(i)))
#     builder.adjust(4)
#     await message.answer('Выберите число',reply_markup=builder.as_markup(resize_keyboard=True))
# async def main():
#     await dp.start_polling(bot)
# if __name__=='__main__':
#     asyncio.run(main())


#23
# logging.basicConfig(level=logging.INFO)
# bot=Bot(token='8180330555:AAHUUKpbichVQjk4PlnOuG9t9SlDdMEeuzE')
# dp=Dispatcher()
# @dp.message(Command('start'))
# async def cmd_start(message: types.Message):
#     await message.answer('Hello!')
# @dp.message(Command('special_buttons'))
# async def cmd_special_buttons(message:types.Message):
#     builder=ReplyKeyboardBuilder()
#     builder.row(types.KeyboardButton(text='Запросить геолокацию',request_location=True),types.KeyboardButton(text='Запросить контакт',request_contact=True))
#     builder.row(types.KeyboardButton(text='Создать викторину',request_poll=types.KeyboardButtonPollType(type='quiz')))
#     builder.row(types.KeyboardButton(text='Выбрать премиум пользователя',request_user=types.KeyboardButtonRequestUser(request_id=1,user_is_premium=True)),types.KeyboardButton(text='Выбрать супергруппу с форумами',request_chat=types.KeyboardButtonRequestChat(request_id=2,chat_is_channel=False,chat_is_forum=True)))
#     await message.answer('Выберите действие:',reply_markup=builder.as_markup(resize_keyboard=True))
# @dp.message(F.user_shared)
# async def on_user_shared(message:types.Message):
#     print(f'Request:{message.user_shared.request_id}.'
#           f'User ID:{message.user_shared.user_id}')
# @dp.message(F.chat_shared)
# async def on_user_shared(message:types.Message):
#     print(f'Request:{message.chat_shared.request_id}.'
#           f'User ID:{message.chat_shared.chat_id}')
# async def main():
#     await dp.start_polling(bot)
# if __name__=='__main__':
#     asyncio.run(main())


#24
# logging.basicConfig(level=logging.INFO)
# bot=Bot(token='8180330555:AAHUUKpbichVQjk4PlnOuG9t9SlDdMEeuzE')
# dp=Dispatcher()
# @dp.message(Command('start'))
# async def cmd_start(message: types.Message):
#     await message.answer('Hello!')
# @dp.message(Command('random'))
# async def cmd_random(message:types.Message):
#     builder=InlineKeyboardBuilder()
#     builder.add(types.InlineKeyboardButton(text='Нажми меня',callback_data='random_value'))
#     await message.answer('Нажмите кнопку,что бы бот отправил число от 1 до 10',reply_markup=builder.as_markup())
# @dp.callback_query(F.data=='random_value')
# async def send_random_value(callback:types.CallbackQuery):
#     await callback.message.answer(str(randint(1,10)))
#     await callback.answer(text='Спасибо,что воспользовался ботом!',show_alert=True)
# async def main():
#     await dp.start_polling(bot)
# if __name__=='__main__':
#     asyncio.run(main())



#25
# logging.basicConfig(level=logging.INFO)
# bot=Bot(token='8180330555:AAHUUKpbichVQjk4PlnOuG9t9SlDdMEeuzE')
# dp=Dispatcher()
# user_data={}
# def get_keyboard():
#     buttons=[[types.InlineKeyboardButton(text='-1',callback_data='num_decr'),types.InlineKeyboardButton(text='+1',callback_data='num_incr')]]
#     keyboard=types.InlineKeyboardMarkup(inline_keyboard=buttons)
#     return keyboard
# async def update_num_text(message:types.Message,new_value:int):
#     with suppress(TelegramBadRequest):
#         await message.edit_text(f'Укажите число:{new_value}',reply_markup=get_keyboard())
# @dp.message(Command('numbers'))
# async def cmd_numbers(message:types.Message):
#     user_data[message.from_user.id]=0
#     await message.answer('Укажите число: 0',reply_markup=get_keyboard())
# @dp.callback_query(F.data.startswith('num_'))
# async def callbacks_num(callback:types.CallbackQuery):
#     user_value=user_data.get(callback.from_user.id,0)
#     action=callback.data.split('_')[1]
#     if action=='incr':
#         user_data[callback.from_user.id]=user_value+1
#         await update_num_text(callback.message,user_value+1)
#     elif action=='decr':
#         user_data[callback.from_user.id]=user_value-1
#         await update_num_text(callback.message,user_value-1)
#     elif action=='finish':
#         await callback.message.edit_text(f'Итого:{user_value}')
#     await callback.answer()
# @dp.message(Command('start'))
# async def cmd_start(message: types.Message):
#     await message.answer('Hello!')
# async def main():
#     await dp.start_polling(bot)
# if __name__=='__main__':
#     asyncio.run(main())



#26
# logging.basicConfig(level=logging.INFO)
# bot=Bot(token='8180330555:AAHUUKpbichVQjk4PlnOuG9t9SlDdMEeuzE')
# dp=Dispatcher()
# class NumbersCallbackFactory(CallbackData,prefix='fabnum'):
#     action:str
#     value:Optional[int]=None
# user_data={}
# def get_keyboard_fab():
#     builder=InlineKeyboardBuilder()
#     builder.button(text='-2',callback_data=NumbersCallbackFactory(action='change',value=-2))
#     builder.button(text='-1',callback_data=NumbersCallbackFactory(action='change',value=-1))
#     builder.button(text='+1',callback_data=NumbersCallbackFactory(action='change',value=1))
#     builder.button(text='+2',callback_data=NumbersCallbackFactory(action='change',value=2))
#     builder.button(text='Потвердить',callback_data=NumbersCallbackFactory(action='finish'))
#     builder.adjust(4)
#     return builder.as_markup()
# @dp.message(Command('start'))
# async def cmd_start(message: types.Message):
#     await message.answer('Hello!')
# async def update_num_text_fab(message:types.Message,new_value:int):
#     with suppress(TelegramBadRequest):
#         await message.edit_text(f'Укажите число:{new_value}',reply_markup=get_keyboard_fab())
# @dp.message(Command('numbers_fab'))
# async def cmd_numbers_fab(message:types.Message):
#     user_data[message.from_user.id] = 0
#     await message.answer('Укажите число:0',reply_markup=get_keyboard_fab())
# @dp.callback_query(NumbersCallbackFactory.filter(F.action=='change'))
# async def callbacks_num_change_fab(callback:types.CallbackQuery,callback_data:NumbersCallbackFactory):
#     user_value=user_data.get(callback.from_user.id,0)
#     user_data[callback.from_user.id]=user_value+callback_data.value
#     await update_num_text_fab(callback.message,user_value+callback_data.value)
#     await callback.answer()
# @dp.callback_query(NumbersCallbackFactory.filter(F.action=='finish'))
# async def callbacks_num_finish_fab(callback:types.CallbackQuery):
#     user_value=user_data.get(callback.from_user.id,0)
#     await callback.message.edit_text(f'Итого:{user_value}')
#     await callback.answer()
# async def main():
#     await dp.start_polling(bot)
# if __name__=='__main__':
#     asyncio.run(main())



#27
# logging.basicConfig(level=logging.INFO)
# bot=Bot(token='8180330555:AAHUUKpbichVQjk4PlnOuG9t9SlDdMEeuzE')
# dp=Dispatcher()
# dp.callback_query.middleware(CallbackAnswerMiddleware(pre=False,text='Готово',show_alert=True))
# @dp.message(Command('start'))
# async def cmd_start(message: types.Message):
#     await message.answer('Hello!')
# @dp.callback_query()
# async def my_handler(callback:types.CallbackQuery,callback_answer:CallbackAnswer):
#     await callback.answer('Привет')
#     if <everything is ok>:
#
# async def main():
#     await dp.start_polling(bot)
# if __name__=='__main__':
#     asyncio.run(main())



#28
# logging.basicConfig(level=logging.INFO)
# async def main():
#     bot=Bot(token='8180330555:AAHUUKpbichVQjk4PlnOuG9t9SlDdMEeuzE')
#     dp=Dispatcher()
#     dp.include_routers(questions.router,different_types.router)
#     await bot.delete_webhook(drop_pending_updates=True)
#     await dp.start_polling(bot)
# if __name__=='__main__':
#     asyncio.run(main())



#29
# logging.basicConfig(level=logging.INFO)
# async def main():
#     bot=Bot(token='8180330555:AAHUUKpbichVQjk4PlnOuG9t9SlDdMEeuzE')
#     dp=Dispatcher()
#     dp.include_routers(questions.router,)
#     await bot.delete_webhook(drop_pending_updates=True)
#     await dp.start_polling(bot)
# if __name__=='__main__':
#     asyncio.run(main())



#30
# maintenance_router=Router()
# maintenance_router.message.filter(MagicData(F.maintenance_mode.is_(True)))
# maintenance_router.callback_query.filter(MagicData(F.maintenance_mode.is_(True)))
# regular_router=Router()
# @maintenance_router.message()
# async def any_message(message:Message):
#     await message.answer('Бот в режиме обслуживания.Пожалуйста,подождите.')
# @maintenance_router.callback_query()
# async def any_callback(callback:CallbackQuery):
#     await callback.answer(text='Бот в режиме обслуживания.Пожалуйста,подождите',show_alert=True)
# @regular_router.message(CommandStart())
# async def cmd_start(message:Message):
#     builder=InlineKeyboardBuilder()
#     builder.button(text='Нажми на меня',callback_data='anything')
#     await message.answer(text='Какой-то текст с кнопкой',reply_markup=builder.as_markup())
# @regular_router.callback_query(F.data=='anything')
# async def callback_anything(callback:CallbackQuery):
#     await callback.answer(text='Это какое-то обычное действие',show_alert=True)
# async def main()->None:
#     bot = Bot(token='8180330555:AAHUUKpbichVQjk4PlnOuG9t9SlDdMEeuzE')
#     dp=Dispatcher()
#     dp.include_routers(maintenance_router,regular_router)
#     await bot.delete_webhook(drop_pending_updates=True)
#     await dp.start_polling(bot)
# if __name__=='__main__':
#     logging.basicConfig(level=logging.INFO,stream=sys.stdout)
#     asyncio.run(main())



#31
# class SlowpokeMiddleware(BaseMiddleware):
#     def __init__(self, sleep_sec: int):
#         self.sleep_sec = sleep_sec
#     async def __call__(self, handler: Callable[[TelegramObject, Dict[str, Any]], Awaitable[Any]], event: TelegramObject,data: Dict[str, Any], ) -> Any:
#         await asyncio.sleep(self.sleep_sec)
#         result = await handler(event, data)
#         print(f"Handler was delayed by {self.sleep_sec} seconds")
#         return result
# router1=Router()
# router2=Router()
# router1.message.middleware(SlowpokeMiddleware(sleep_sec=5))
# router2.message.middleware(SlowpokeMiddleware(sleep_sec=10))
# @router1.message(Command('hi'))
# async def cmd_hi(message:Message):
#     await message.answer('Привет')
# @router2.message(Command('hi1'))
# async def cmd_hi(message:Message):
#     await message.answer('Привет!!!!!!!!!!!!!')
# logging.basicConfig(level=logging.INFO,stream=sys.stdout)
# async def main():
#     bot=Bot(token='8180330555:AAHUUKpbichVQjk4PlnOuG9t9SlDdMEeuzE')
#     dp=Dispatcher()
#     dp.include_routers(router1,router2)
#     await bot.delete_webhook(drop_pending_updates=True)
#     await dp.start_polling(bot)
# if __name__=='__main__':
#     asyncio.run(main())


#32
# router=Router()
# @router.message(Command('happymonth'))
# async def cmd_happymonth(message:Message,internal_id:int,is_happy_month:bool):
#     phrases=[f'Ваш ID в нашем сервисе:{internal_id}']
#     if is_happy_month:
#         phrases.append('Сейчас ваш счастливый месяц')
#     else:
#         phrases.append('В этом месяце будьте осторожнее...')
#     await message.answer('.'.join(phrases))
# async def main():
#     bot = Bot(token='8180330555:AAHUUKpbichVQjk4PlnOuG9t9SlDdMEeuzE')
#     dp=Dispatcher()
#     dp.include_router(router)
#     await bot.delete_webhook(drop_pending_updates=True)
#     await dp.start_polling(bot)
#     dp.update.outer_middleware(middlewareinternalid.UserInternalIdMiddleware())
#     router.message.middleware(middlewareinternalid.HappyMonthMiddleware())
# if __name__=='__main__':
#     logging.basicConfig(level=logging.INFO,stream=sys.stdout)
#     asyncio.run(main())



#33
# router=Router()
# class WeekendCallbackMiddleware(BaseMiddleware):
#     def is_weekend(self)->bool:
#         return datetime.utcnow().weekday() in (5,6)
#     async def __call__(self,handler:Callable[[TelegramObject,Dict[str,Any]],Awaitable[Any]],event:TelegramObject,data:Dict[str,Any])->Any:
#         if not isinstance(event,CallbackQuery):
#             return await handler(event,data)
#         if not self.is_weekend():
#             return await handler(event,data)
#         await event.answer('Какая работа?Завод остановлен до понедельника!',show_alert=True)
#         return
# @router.message(Command('checkin'))
# async def cmd_checkin(message:Message):
#     builder=InlineKeyboardBuilder()
#     builder.button(text='Я на работе!',callback_data='checkin')
#     await message.answer(text='Нажимай эту кнопку только по будним дням!',reply_markup=builder.as_markup())
# @router.callback_query(F.data=='checkin')
# async def callback_checkin(callback:CallbackQuery):
#     await callback.answer(text='Спасибо,что потвердили свое присутствие!',show_alert=True)
# async def main():
#     bot = Bot(token='8180330555:AAHUUKpbichVQjk4PlnOuG9t9SlDdMEeuzE')
#     dp=Dispatcher()
#     dp.callback_query.outer_middleware(WeekendCallbackMiddleware())
#     dp.include_router(router)
#     await bot.delete_webhook(drop_pending_updates=True)
#     await dp.start_polling(bot)
# if __name__=='__main__':
#     logging.basicConfig(level=logging.INFO,stream=sys.stdout)
#     asyncio.run(main())


#34
# logging.basicConfig(level=logging.INFO,stream=sys.stdout)
# async def main():
#     bot=Bot(token='8180330555:AAHUUKpbichVQjk4PlnOuG9t9SlDdMEeuzE')
#     dp=Dispatcher()
#     dp.include_routers(in_pm.router)
#     await bot.delete_webhook(drop_pending_updates=True)
#     await dp.start_polling(bot)
# if __name__=='__main__':
#     asyncio.run(main())



#35
# logging.basicConfig(level=logging.INFO,stream=sys.stdout)
# async def main():
#     bot=Bot(token='8180330555:AAHUUKpbichVQjk4PlnOuG9t9SlDdMEeuzE')
#     dp=Dispatcher()
#     dp.include_routers(bot_in_group.router)
#     await bot.delete_webhook(drop_pending_updates=True)
#     await dp.start_polling(bot)
# if __name__=='__main__':
#     asyncio.run(main())


#36
# class ChatActionMiddleware(BaseMiddleware):
#     async def __call__(self,handler:Callable[[TelegramObject,Dict[str,Any]],Awaitable[Any]],event:TelegramObject,data:Dict[str,Any])->Any:
#         long_operation_type=get_flag(data,'long_operation')
#         if not long_operation_type:
#             return await handler(event,data)
#         async with ChatActionSender(action=long_operation_type,chat_id=event.chat.id):
#             return await handler(event,data)
# logging.basicConfig(level=logging.INFO,stream=sys.stdout)
# dp=Dispatcher()
# @dp.message(Command('start'),flags={'long_operation':'upload_video_note'})
# async def cmd_start(message:Message):
#     await message.answer('Привет')
# async def main():
#     bot=Bot(token='8180330555:AAHUUKpbichVQjk4PlnOuG9t9SlDdMEeuzE')
#     await bot.delete_webhook(drop_pending_updates=True)
#     await dp.start_polling(bot)
# if __name__=='__main__':
#     asyncio.run(main())



#37
# async def main():
#     logging.basicConfig(level=logging.INFO,stream=sys.stdout,format='%(asctime)s-%(levelname)s-%%(name)s-%(message)s')
#     dp=Dispatcher()
#     bot = Bot(token='8180330555:AAHUUKpbichVQjk4PlnOuG9t9SlDdMEeuzE')
#     dp.include_routers(in_pm.router,event_in_group.router,bot_in_group.router,admin_changes_in_group.router)
#     await bot.delete_webhook(drop_pending_updates=True)
#     admins=await bot.get_chat_administrators('-5154020793')
#     admin_ids={admin.user.id for admin in admins}
#     await dp.start_polling(bot,admins=admin_ids)
# if __name__=='__main__':
#     asyncio.run(main())



#38
# logging.basicConfig(level=logging.INFO,stream=sys.stdout)
# async def main():
#     dp = Dispatcher(storage=MemoryStorage(),fsm_strategy=FSMStrategy.CHAT)
#     bot = Bot(token='8180330555:AAHUUKpbichVQjk4PlnOuG9t9SlDdMEeuzE')
#     dp.include_router(common.router)
#     dp.include_router(ordering_food.router)
#     dp.include_router(drink.router)
#     await dp.start_polling(bot)
# if __name__ == '__main__':
#     asyncio.run(main())



#39
# token= "8180330555:AAHDX5a3bKZ_XiSJQV2mpuF0ujjcPygqBxI"
# db = {
#     "links": [
#         {"id": "1", "title": "Google", "url": "https://google.com"},
#         {"id": "2", "title": "Aiogram Docs", "url": "https://docs.aiogram.dev"}
#     ],
#     "images": [
#         {"id": "1", "title": "Nature", "url": "picsum.photos"},
#         {"id": "2", "title": "City", "url": "picsum.photos"}
#     ]
# }
#
# def add_data(category, title, url):
#     db[category].append({"id": str(uuid.uuid4()), "title": title, "url": url})
# def get_data(category):
#     return db.get(category, [])
# def delete_data(category, title):
#     initial_len = len(db[category])
#     db[category] = [item for item in db[category] if item['title'].lower() != title.lower()]
#     return len(db[category]) < initial_len
# class Form(StatesGroup):
#     waiting_for_save_type = State()
#     waiting_for_save_content = State()
#     waiting_for_delete_type = State()
#     waiting_for_delete_title = State()
# router = Router()
# @router.message(CommandStart())
# async def cmd_start(message: Message):
#     await message.answer("Бот запущен. Доступны /save и /delete. В инлайне: @bot links или @bot images")
# @router.message(Command("help"))
# async def cmd_help(message: Message):
#     await message.answer("Команды:\n/save - добавить данные\n/delete - удалить данные\n/cancel - отмена")
# @router.message(Command("cancel"))
# @router.message(F.text.casefold() == "cancel")
# async def cmd_cancel(message: Message, state: FSMContext):
#     await state.clear()
#     await message.answer("Процесс прерван.")
# @router.message(Command("save"))
# async def cmd_save(message: Message, state: FSMContext):
#     await state.set_state(Form.waiting_for_save_type)
#     await message.answer("Что сохраняем? Напишите 'links' или 'images'")
# @router.message(Form.waiting_for_save_type, F.text.in_(["links", "images"]))
# async def process_save_type(message: Message, state: FSMContext):
#     await state.update_data(cat=message.text)
#     await state.set_state(Form.waiting_for_save_content)
#     await message.answer("Введите название и ссылку через пробел")
# @router.message(Form.waiting_for_save_content)
# async def process_save_content(message: Message, state: FSMContext):
#     try:
#         title, url = message.text.split(maxsplit=1)
#         data = await state.get_data()
#         add_data(data['cat'], title, url)
#         await state.clear()
#         await message.answer(f"Успешно добавлено в {data['cat']}!")
#     except ValueError:
#         await message.answer("Ошибка. Введите: Название Ссылка")
# @router.message(Command("delete"))
# async def cmd_delete(message: Message, state: FSMContext):
#     await state.set_state(Form.waiting_for_delete_type)
#     await message.answer("Из какой категории удалить? (links/images)")
# @router.message(Form.waiting_for_delete_type, F.text.in_(["links", "images"]))
# async def process_del_type(message: Message, state: FSMContext):
#     await state.update_data(cat=message.text)
#     await state.set_state(Form.waiting_for_delete_title)
#     await message.answer("Введите название элемента для удаления")
# @router.message(Form.waiting_for_delete_title)
# async def process_del_title(message: Message, state: FSMContext):
#     data = await state.get_data()
#     if delete_data(data['cat'], message.text):
#         await message.answer("Удалено!")
#     else:
#         await message.answer("Элемент не найден.")
#     await state.clear()
# @router.inline_query(F.query == "links")
# async def inline_links(inline_query: InlineQuery):
#     items = get_data("links")
#     results = [
#         InlineQueryResultArticle(
#             id=item['id'],
#             title=item['title'],
#             input_message_content=InputTextMessageContent(message_text=f"{item['title']}: {item['url']}")
#         ) for item in items
#     ]
#     await inline_query.answer(results=results, cache_time=1)
# @router.inline_query(F.query == "images")
# async def inline_images(inline_query: InlineQuery):
#     items = get_data("images")
#     results = [
#         InlineQueryResultPhoto(
#             id=item['id'],
#             photo_url=item['url'],
#             thumbnail_url=item['url'],
#             title=item['title']
#         ) for item in items
#     ]
#     await inline_query.answer(results=results, cache_time=1)
# logging.basicConfig(level=logging.INFO,stream=sys.stdout)
# async def main():
#     bot = Bot(token=token)
#     dp = Dispatcher()
#     dp.include_router(router)
#     await dp.start_polling(bot)
# if __name__ == "__main__":
#     asyncio.run(main())



#40
# def get_fake_results(start_num:int,size:int=50)->list[int]:
#     overall_items=195
#     if start_num>=overall_items:
#         return []
#     elif start_num+size>=overall_items:
#         return list(range(start_num,overall_items+1))
#     else:
#         return list(range(start_num,start_num+size))
# router=Router()
# @router.inline_query(F.query=='long')
# async def pagination_demo(inline_query:InlineQuery):
#     offset=int(inline_query.offset) if inline_query.offset else 1
#     results=[InlineQueryResultArticle(id=str(item_num),title=f'Обьект №{item_num}',input_message_content=InputTextMessageContent(message_text=f'Обьект №{item_num}')) for item_num in get_fake_results(offset)]
#     if len(results)<50:
#         await inline_query.answer(results,is_personal=True)
#     else:
#         await inline_query.answer(results,is_personal=True,next_offset=str(offset+50))
# logging.basicConfig(level=logging.INFO,stream=sys.stdout)
# async def main():
#     bot = Bot(token="8180330555:AAFzTboJrhtmhaOgHckUTPNxwhWMeUIJZnk")
#     dp = Dispatcher()
#     dp.include_router(router)
#     await dp.start_polling(bot)
# if __name__ == "__main__":
#     asyncio.run(main())



#41
# def get_fake_results(start_num:int,size:int=50)->list[int]:
#     overall_items=195
#     if start_num>=overall_items:
#         return []
#     elif start_num+size>=overall_items:
#         return list(range(start_num,overall_items+1))
#     else:
#         return list(range(start_num,start_num+size))
# router=Router()
# @router.inline_query(F.query=='long')
# async def pagination_demo(inline_query:InlineQuery):
#     offset=int(inline_query.offset) if inline_query.offset else 1
#     results=[InlineQueryResultArticle(id=str(item_num),title=f'Обьект №{item_num}',input_message_content=InputTextMessageContent(message_text=f'Обьект №{item_num}')) for item_num in get_fake_results(offset)]
#     if len(results)<50:
#         await inline_query.answer(results,is_personal=True)
#     else:
#         await inline_query.answer(results,is_personal=True,next_offset=str(offset+50))
# @router.chosen_inline_result()
# async def pagination_demo(chosen_result:ChosenInlineResult):
#     print(f"After'{chosen_result.query}'query user chose option with ID'{chosen_result.result_id}'")
# logging.basicConfig(level=logging.INFO,stream=sys.stdout)
# async def main():
#     bot = Bot(token="8180330555:AAFzTboJrhtmhaOgHckUTPNxwhWMeUIJZnk")
#     dp = Dispatcher()
#     dp.include_router(router)
#     await dp.start_polling(bot)
# if __name__ == "__main__":
#     asyncio.run(main())



#42
