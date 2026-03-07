# from random import randint
# from typing import Any,Callable,Dict,Awaitable
# from datetime import datetime
# from aiogram import BaseMiddleware
# from aiogram.types import TelegramObject
# class UserInternalIdMiddleware(BaseMiddleware):
#     def get_internal_id(self,user_id:int)->int:
#         return randint(100_000_000,900_000_000)+user_id
#     async def __call__(self,handler:Callable[[TelegramObject,Dict[str,Any]],Awaitable[Any]],event:TelegramObject,data:Dict[str,Any])->Any:
#         user=data['event_from_user']
#         data['internal_id']=self.get_internal_id(user.id)
# class HappyMonthMiddleware(BaseMiddleware):
#     async def __call__(self,handler:Callable[[TelegramObject,Dict[str,Any]],Awaitable[Any]],event:TelegramObject,data:Dict[str,Any])->Any:
#         internal_id:int=data['internal_id']
#         current_month:int=datetime.now().month
#         is_happy_month:bool=(internal_id%12)==current_month
#         data['is_happy_month']=is_happy_month
#         return await handler(event,data)