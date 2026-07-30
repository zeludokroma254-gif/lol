from aiogram import F, Router
from aiogram.filters import CommandStart
from aiogram.types import Message

import keyboards as kb
import texts

router = Router()


@router.message(CommandStart())
async def start(message: Message) -> None:
    name = message.from_user.first_name or "путник"
    await message.answer(
        texts.WELCOME.format(name=name),
        reply_markup=kb.main_menu(),
    )


@router.message(F.text == "📜 О лавке")
async def about(message: Message) -> None:
    await message.answer(texts.ABOUT)


@router.message(F.text == "✉️ Связаться")
async def contact(message: Message) -> None:
    await message.answer(texts.CONTACT)
