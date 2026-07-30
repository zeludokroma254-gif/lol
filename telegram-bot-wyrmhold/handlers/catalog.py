from aiogram import F, Router
from aiogram.types import CallbackQuery, Message

import cart
import keyboards as kb
import texts
from catalog import BOOKS_BY_ID

router = Router()


@router.message(F.text == "📚 Каталог")
async def open_catalog(message: Message) -> None:
    await message.answer(texts.CATALOG_INTRO, reply_markup=kb.genres_kb())


@router.callback_query(F.data == "catalog:open")
async def back_to_genres(callback: CallbackQuery) -> None:
    await callback.message.edit_text(
        texts.CATALOG_INTRO, reply_markup=kb.genres_kb()
    )
    await callback.answer()


@router.callback_query(F.data.startswith("genre:"))
async def show_genre(callback: CallbackQuery) -> None:
    genre_id = callback.data.split(":", 1)[1]
    await callback.message.edit_text(
        texts.genre_intro(genre_id), reply_markup=kb.genre_books_kb(genre_id)
    )
    await callback.answer()


@router.callback_query(F.data.startswith("book:"))
async def show_book(callback: CallbackQuery) -> None:
    book = BOOKS_BY_ID[callback.data.split(":", 1)[1]]
    await callback.message.edit_text(
        texts.book_card(book), reply_markup=kb.book_kb(book)
    )
    await callback.answer()


@router.callback_query(F.data.startswith("add:"))
async def add_to_cart(callback: CallbackQuery) -> None:
    book_id = callback.data.split(":", 1)[1]
    qty = cart.add(callback.from_user.id, book_id)
    book = BOOKS_BY_ID[book_id]
    await callback.answer(f"«{book.title}» в корзине · {qty} шт.", show_alert=False)
