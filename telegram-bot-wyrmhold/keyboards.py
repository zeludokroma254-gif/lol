from aiogram.types import (
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    KeyboardButton,
    ReplyKeyboardMarkup,
)

import cart
from catalog import BOOKS_BY_ID, GENRES, Book, books_in_genre


def main_menu() -> ReplyKeyboardMarkup:
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="📚 Каталог"), KeyboardButton(text="🛒 Корзина")],
            [KeyboardButton(text="📜 О лавке"), KeyboardButton(text="✉️ Связаться")],
        ],
        resize_keyboard=True,
        input_field_placeholder="Выберите раздел лавки…",
    )


def genres_kb() -> InlineKeyboardMarkup:
    rows = [
        [
            InlineKeyboardButton(
                text=f"{genre.emoji} {genre.title}",
                callback_data=f"genre:{genre.id}",
            )
        ]
        for genre in GENRES
    ]
    rows.append([InlineKeyboardButton(text="🛒 Корзина", callback_data="cart:open")])
    return InlineKeyboardMarkup(inline_keyboard=rows)


def genre_books_kb(genre_id: str) -> InlineKeyboardMarkup:
    rows = [
        [
            InlineKeyboardButton(
                text=f"{book.title} — {book.price} ₽",
                callback_data=f"book:{book.id}",
            )
        ]
        for book in books_in_genre(genre_id)
    ]
    rows.append(
        [InlineKeyboardButton(text="‹ К жанрам", callback_data="catalog:open")]
    )
    return InlineKeyboardMarkup(inline_keyboard=rows)


def book_kb(book: Book) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="🪶 В корзину", callback_data=f"add:{book.id}"
                )
            ],
            [
                InlineKeyboardButton(
                    text="‹ Назад", callback_data=f"genre:{book.genre}"
                ),
                InlineKeyboardButton(text="🛒 Корзина", callback_data="cart:open"),
            ],
        ]
    )


def cart_kb(user_id: int) -> InlineKeyboardMarkup:
    rows: list[list[InlineKeyboardButton]] = []

    for book_id, qty in cart.items(user_id).items():
        book = BOOKS_BY_ID[book_id]
        rows.append(
            [
                InlineKeyboardButton(text="−", callback_data=f"dec:{book_id}"),
                InlineKeyboardButton(
                    text=f"{book.title[:22]} · {qty}",
                    callback_data="noop",
                ),
                InlineKeyboardButton(text="+", callback_data=f"inc:{book_id}"),
                InlineKeyboardButton(text="✕", callback_data=f"del:{book_id}"),
            ]
        )

    if rows:
        rows.append(
            [
                InlineKeyboardButton(
                    text="🕯 Оформить заказ", callback_data="order:start"
                )
            ]
        )
        rows.append(
            [InlineKeyboardButton(text="🗑 Очистить", callback_data="cart:clear")]
        )

    rows.append(
        [InlineKeyboardButton(text="📚 В каталог", callback_data="catalog:open")]
    )
    return InlineKeyboardMarkup(inline_keyboard=rows)


def confirm_order_kb() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="✅ Подтвердить", callback_data="order:confirm"
                ),
                InlineKeyboardButton(text="✕ Отменить", callback_data="order:cancel"),
            ]
        ]
    )
