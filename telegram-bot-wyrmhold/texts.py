import cart
from catalog import BOOKS_BY_ID, GENRES_BY_ID, Book

RULE = "─" * 22

WELCOME = (
    "🕯 <b>Wyrmhold Press</b>\n"
    f"<i>{RULE}</i>\n\n"
    "Приветствуем в лавке, {name}.\n\n"
    "Мы переплетаем фэнтези вручную малыми тиражами: вощёная нить, "
    "тиснёная обложка, восковая печать на каждом экземпляре.\n\n"
    "Выберите раздел ниже, чтобы начать."
)

ABOUT = (
    "📜 <b>О лавке</b>\n"
    f"<i>{RULE}</i>\n\n"
    "Мастерская Wyrmhold работает в Ашволдских холмах.\n\n"
    "• Каждый корешок сшит вручную вощёной льняной нитью\n"
    "• Обложки печатаются высокой печатью, по одному листу\n"
    "• Тиражи ограничены — распроданное издание уходит в архив\n\n"
    "Доставка по России — 5–9 дней. Отправка в течение суток "
    "после подтверждения заказа."
)

CONTACT = (
    "✉️ <b>Связаться с переплётчиком</b>\n"
    f"<i>{RULE}</i>\n\n"
    "Напишите нам, если нужен особый переплёт, подарочная упаковка "
    "или помощь с выбором.\n\n"
    "Телеграм: @wyrmhold_press\n"
    "Почта: bind@wyrmhold.press\n"
    "Часы работы: пн–сб, 10:00–19:00"
)

CATALOG_INTRO = (
    "📚 <b>Каталог</b>\n"
    f"<i>{RULE}</i>\n\n"
    "Выберите жанр — покажем издания текущего тиража."
)


def genre_intro(genre_id: str) -> str:
    genre = GENRES_BY_ID[genre_id]
    return (
        f"{genre.emoji} <b>{genre.title}</b>\n"
        f"<i>{RULE}</i>\n\n"
        "Издания в наличии:"
    )


def book_card(book: Book) -> str:
    return (
        f"<b>{book.title}</b>\n"
        f"<i>{book.author}</i>\n"
        f"<i>{RULE}</i>\n\n"
        f"{book.blurb}\n\n"
        f"📖 {book.pages} стр.\n"
        f"🪡 {book.binding}\n\n"
        f"<b>{book.price} ₽</b>"
    )


def cart_view(user_id: int) -> str:
    if cart.is_empty(user_id):
        return (
            "🛒 <b>Корзина</b>\n"
            f"<i>{RULE}</i>\n\n"
            "Пока пусто. Загляните в каталог — там шесть изданий "
            "текущего тиража."
        )

    lines = ["🛒 <b>Корзина</b>", f"<i>{RULE}</i>", ""]
    for book_id, qty in cart.items(user_id).items():
        book = BOOKS_BY_ID[book_id]
        lines.append(f"• {book.title}")
        lines.append(f"  {qty} × {book.price} ₽ = <b>{book.price * qty} ₽</b>")
        lines.append("")

    lines.append(f"<i>{RULE}</i>")
    lines.append(f"Всего книг: {cart.total_qty(user_id)}")
    lines.append(f"К оплате: <b>{cart.total_price(user_id)} ₽</b>")
    return "\n".join(lines)


ASK_NAME = (
    "🕯 <b>Оформление заказа</b>\n"
    f"<i>{RULE}</i>\n\n"
    "Шаг 1 из 3. Как к вам обращаться?"
)

ASK_PHONE = "Шаг 2 из 3. Укажите телефон для связи с курьером."

ASK_ADDRESS = "Шаг 3 из 3. Куда доставить заказ? Город, улица, дом, индекс."


def order_summary(user_id: int, name: str, phone: str, address: str) -> str:
    lines = [
        "📋 <b>Проверьте заказ</b>",
        f"<i>{RULE}</i>",
        "",
    ]
    for book_id, qty in cart.items(user_id).items():
        book = BOOKS_BY_ID[book_id]
        lines.append(f"• {book.title} × {qty} — {book.price * qty} ₽")

    lines += [
        "",
        f"<i>{RULE}</i>",
        f"Получатель: <b>{name}</b>",
        f"Телефон: {phone}",
        f"Адрес: {address}",
        "",
        f"Итого: <b>{cart.total_price(user_id)} ₽</b>",
    ]
    return "\n".join(lines)


def order_done(order_id: str) -> str:
    return (
        "✅ <b>Заказ принят</b>\n"
        f"<i>{RULE}</i>\n\n"
        f"Номер заказа: <code>{order_id}</code>\n\n"
        "Переплётчик получил вашу заявку. Мы свяжемся в течение "
        "рабочего дня, чтобы подтвердить состав и сроки.\n\n"
        "Благодарим, что выбрали Wyrmhold Press. 🕯"
    )
