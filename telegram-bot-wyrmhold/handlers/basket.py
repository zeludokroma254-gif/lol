from aiogram import F, Router
from aiogram.exceptions import TelegramBadRequest
from aiogram.types import CallbackQuery, Message

import cart
import keyboards as kb
import texts

router = Router()


async def _refresh(callback: CallbackQuery) -> None:
    user_id = callback.from_user.id
    try:
        await callback.message.edit_text(
            texts.cart_view(user_id), reply_markup=kb.cart_kb(user_id)
        )
    except TelegramBadRequest:
        pass


@router.message(F.text == "🛒 Корзина")
async def open_cart_message(message: Message) -> None:
    user_id = message.from_user.id
    await message.answer(texts.cart_view(user_id), reply_markup=kb.cart_kb(user_id))


@router.callback_query(F.data == "cart:open")
async def open_cart(callback: CallbackQuery) -> None:
    await _refresh(callback)
    await callback.answer()


@router.callback_query(F.data.startswith("inc:"))
async def increment(callback: CallbackQuery) -> None:
    cart.add(callback.from_user.id, callback.data.split(":", 1)[1])
    await _refresh(callback)
    await callback.answer()


@router.callback_query(F.data.startswith("dec:"))
async def decrement(callback: CallbackQuery) -> None:
    user_id = callback.from_user.id
    book_id = callback.data.split(":", 1)[1]
    current = cart.items(user_id).get(book_id, 0)
    cart.set_qty(user_id, book_id, current - 1)
    await _refresh(callback)
    await callback.answer()


@router.callback_query(F.data.startswith("del:"))
async def delete_item(callback: CallbackQuery) -> None:
    cart.remove(callback.from_user.id, callback.data.split(":", 1)[1])
    await _refresh(callback)
    await callback.answer("Убрано из корзины")


@router.callback_query(F.data == "cart:clear")
async def clear_cart(callback: CallbackQuery) -> None:
    cart.clear(callback.from_user.id)
    await _refresh(callback)
    await callback.answer("Корзина пуста")


@router.callback_query(F.data == "noop")
async def noop(callback: CallbackQuery) -> None:
    await callback.answer()
