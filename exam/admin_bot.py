import logging
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
import sys
import asyncio
from aiogram import Bot, Dispatcher, Router
from aiogram.filters import CommandStart
from aiogram.types import Message
from exam import group_user_admin_bot_show
router_start = Router()
@router_start.message(CommandStart())
async def cmd_start_info(message: Message):
    await message.answer('Это админ бот со своими правилами которые вы выберите.\n'
                         'Что бы увидеть админов,модераторов и тд введите команду /admins в группе.\n'
                         'Этот бот используется в группах для работы добавьте его в всвою группу и сделайте его админом')
logging.basicConfig(level=logging.INFO, stream=sys.stdout)
async def main():
    bot = Bot(token="8180330555:AAEL_Qoke7iprz4YWsg0jiLE4amEW1Y5p4I",default=DefaultBotProperties(parse_mode=ParseMode.HTML))
    dp = Dispatcher()
    dp.include_routers(group_user_admin_bot_show.router,router_start)
    admins = await bot.get_chat_administrators('-1003262735549')
    admin_ids={admin.user.id for admin in admins}
    await dp.start_polling(bot,admins=admin_ids)
    await bot.delete_webhook(drop_pending_updates=True)
if __name__ == "__main__":
    asyncio.run(main())