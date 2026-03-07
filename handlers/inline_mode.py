from aiogram import F,Router
from aiogram.types import Message, CallbackQuery, ReplyKeyboardRemove, InlineQuery, InlineQueryResultArticle, \
    InputTextMessageContent, InlineQueryResultCachedPhoto
from aiogram import html
from typing import Optional
from storage import get_links_by_id, get_images_by_id
router=Router()
@router.inline_query(F.query == "links")
async def show_user_links(inline_query: InlineQuery):
    def get_message_text(
        link: str,
        title: str,
        description: Optional[str]
) -> str:
        text_parts = [f'{html.bold(html.quote(title))}']
        if description:
            text_parts.append(html.quote(description))
        text_parts.append("")
        text_parts.append(link)
        return "\n".join(text_parts)

    results = []
    for link, link_data in get_links_by_id(inline_query.from_user.id).items():
        results.append(InlineQueryResultArticle(
            id=link,
            title=link_data["title"],
            description=link_data["description"],
            input_message_content=InputTextMessageContent(
                message_text=get_message_text(
                    link=link,
                    title=link_data["title"],
                    description=link_data["description"]
                ),
                parse_mode="HTML"
            )
        ))
    await inline_query.answer(results, is_personal=True)
    await inline_query.answer(
        results, is_personal=True,
        switch_pm_text="Добавить ещё »»",
        switch_pm_parameter="add"
    )