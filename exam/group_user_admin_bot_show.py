import time
from aiogram import F, Router
from aiogram.filters import Command
from aiogram.filters.chat_member_updated import ChatMemberUpdatedFilter, KICKED, LEFT, RESTRICTED, MEMBER, \
    ADMINISTRATOR, CREATOR, IS_NOT_MEMBER
from aiogram.types import ChatMemberUpdated, ChatPermissions
from aiogram import Bot
from aiogram.types import Message
router=Router()

@router.message(F.new_chat_members)
async def somebody_added(message:Message):
    for user in message.new_chat_members:
        await message.reply(f'Привет,{user.full_name}')

@router.chat_member(ChatMemberUpdatedFilter(member_status_changed=(KICKED|LEFT|RESTRICTED|MEMBER)>>(ADMINISTRATOR|CREATOR)))
async def admin_promoted(event:ChatMemberUpdated,admins:set[int]):
    admins.add(event.new_chat_member.user.id)
    await event.answer(f'{event.new_chat_member.user.first_name}'
                       f' был(а) повышен(а) до Администратора!')

@router.chat_member(ChatMemberUpdatedFilter(member_status_changed=(KICKED|LEFT|RESTRICTED|MEMBER)<<(ADMINISTRATOR|CREATOR)))
async def admin_demoted(event:ChatMemberUpdated,admins:set[int]):
    admins.discard(event.new_chat_member.user.id)
    await event.answer(f'{event.new_chat_member.user.first_name}'
                       f' был(а) понижен(а) до обычного юзера!')

@router.message(Command('ban'),F.reply_to_message)
async def cmd_ban(message:Message,admins:set[int]):
    if message.from_user.id not in admins:
        await message.answer('У вас недостаточно прав для совершения этого действия')
    else:
        await message.chat.ban(user_id=message.reply_to_message.from_user.id)
        await message.answer('Нарушитель заблокирован')

bot=Bot(token='8180330555:AAHUUKpbichVQjk4PlnOuG9t9SlDdMEeuzE')
router.my_chat_member.filter(F.chat.type.in_({'group','supergroup'}))
chats_variants={'group':'группу','supergroup':'супергруппу'}

@router.my_chat_member(ChatMemberUpdatedFilter(member_status_changed=IS_NOT_MEMBER>>ADMINISTRATOR))
async def bot_added_as_admin(event:ChatMemberUpdated):
    await event.answer(text=f'Привет!Спасибо что добавили меня в {chats_variants[event.chat.type]} как администратора. ID чата:{event.chat.id}')

@router.my_chat_member(ChatMemberUpdatedFilter(member_status_changed=IS_NOT_MEMBER>>MEMBER))
async def bot_added_as_member(event:ChatMemberUpdated):
    chat_info=await bot.get_chat(event.chat.id)
    if chat_info.permissions.can_send_messages:
        await event.answer(text=f'Привет!Спасибо,что добавили меня в {chats_variants[event.chat.type]} {event.chat.title} как обычного участника.ID чата:{event.chat.id}')
k=0
@router.message(F.text.casefold()=='пр')
async def zapret_slova(message:Message,admins:set[int]):
    if message.from_user.id not in admins:
        global k
        if k==0:
            mute_until=int(time.time())+120
            await message.chat.restrict(
                user_id=message.from_user.id,
                permissions=ChatPermissions(can_send_messages=False),
                until_date=mute_until)
            await message.reply('Вы замучены за это на 2 минуту')
            await message.reply('Предупреждение 1 из 3')
            k+=1
        if k==2:
            mute_until = int(time.time()) + 300
            await message.chat.restrict(
                user_id=message.from_user.id,
                permissions=ChatPermissions(can_send_messages=False),
                until_date=mute_until)
            await message.reply('Вы замучены за это на 5 минут')
            await message.reply('Предупреждение 2 из 3')
            k+=1
        if k==3:
            await message.chat.ban(user_id=message.from_user.id)
            await message.reply('Вы забанены за 3/3 предупреждений')
            k=0
    else:
        await message.reply('Вам это прощается')
@router.message(Command('mute'),F.reply_to_message)
async def mute(message:Message,admins:set[int]):
    if message.from_user.id not in admins:
        await message.answer('У вас недостаточно прав для совершения этого действия')
    else:
        mute_until = int(time.time())+120
        await message.chat.restrict(
            user_id=message.reply_to_message.from_user.id,
            permissions=ChatPermissions(can_send_messages=False),
        until_date=mute_until)
        await message.reply("Пользователь в муте на 2 минуты!")

@router.message(Command('unban'),F.reply_to_message)
async def unban(message:Message,admins:set[int]):
    if message.from_user.id not in admins:
        await message.answer('У вас недостаточно прав для совершения этого действия')
    else:
        await message.chat.unban(message.reply_to_message.from_user.id)
        await message.reply('Пользователь разбанен')

@router.message(Command('unmute'),F.reply_to_message)
async def unmute(message:Message,admins:set[int]):
    if message.from_user.id not in admins:
        await message.answer('У вас недостаточно прав для совершения этого действия')
    else:
        await message.chat.restrict(user_id=message.reply_to_message.from_user.id,
            permissions=ChatPermissions(can_send_messages=True))
        await message.reply('Пользователь размучен')