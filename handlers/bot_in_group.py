from aiogram import F,Router,Bot
from aiogram.filters.chat_member_updated import ChatMemberUpdatedFilter,IS_NOT_MEMBER,MEMBER,ADMINISTRATOR
from aiogram.types import ChatMemberUpdated
router=Router()
bot=Bot(token='8180330555:AAHUUKpbichVQjk4PlnOuG9t9SlDdMEeuzE')
router.my_chat_member.filter(F.chat.type.in_({'group','supergroup'}))
chats_variants={'group':'группу','supergroup':'супергруппу'}
@router.my_chat_member(ChatMemberUpdatedFilter(member_status_changed=IS_NOT_MEMBER>>ADMINISTRATOR))
async def bot_added_as_admin(event:ChatMemberUpdated):
    await event.answer(text=f'Привет!Спасибо что добавили меня в {chats_variants[event.chat.type]}как администратора. ID чата:{event.chat.id}')
@router.my_chat_member(ChatMemberUpdatedFilter(member_status_changed=IS_NOT_MEMBER>>MEMBER))
async def bot_added_as_admin(event:ChatMemberUpdated):
    chat_info=await bot.get_chat(event.chat.id)
    if chat_info.permissions.can_send_messages:
        await event.answer(text=f'Привет!Спасибо,что добавили меня в {chats_variants[event.chat.type]} {event.chat.title} как обычного участника.ID чата:{event.chat.id}')
    else:
        print('Как нибудь логируем эту ситуацию')