from collections import defaultdict

from catalog import BOOKS_BY_ID

_carts: dict[int, dict[str, int]] = defaultdict(dict)


def add(user_id: int, book_id: str, qty: int = 1) -> int:
    cart = _carts[user_id]
    cart[book_id] = cart.get(book_id, 0) + qty
    return cart[book_id]


def set_qty(user_id: int, book_id: str, qty: int) -> None:
    cart = _carts[user_id]
    if qty <= 0:
        cart.pop(book_id, None)
    else:
        cart[book_id] = qty


def remove(user_id: int, book_id: str) -> None:
    _carts[user_id].pop(book_id, None)


def clear(user_id: int) -> None:
    _carts[user_id].clear()


def items(user_id: int) -> dict[str, int]:
    return dict(_carts[user_id])


def total_qty(user_id: int) -> int:
    return sum(_carts[user_id].values())


def total_price(user_id: int) -> int:
    return sum(BOOKS_BY_ID[bid].price * qty for bid, qty in _carts[user_id].items())


def is_empty(user_id: int) -> bool:
    return not _carts[user_id]
