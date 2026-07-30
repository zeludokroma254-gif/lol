from dataclasses import dataclass


@dataclass(frozen=True)
class Book:
    id: str
    title: str
    author: str
    price: int
    genre: str
    blurb: str
    pages: int
    binding: str


@dataclass(frozen=True)
class Genre:
    id: str
    title: str
    emoji: str


GENRES: list[Genre] = [
    Genre("epic", "Эпическое фэнтези", "⚔️"),
    Genre("dark", "Тёмное фэнтези", "🌑"),
    Genre("folk", "Фольклорное фэнтези", "🌿"),
]

BOOKS: list[Book] = [
    Book(
        id="cinder-queen",
        title="Клятва Пепельной Королевы",
        author="Марен Искавик",
        price=1490,
        genre="epic",
        blurb=(
            "Свергнутая королева меняет корону на клинок наёмницы — "
            "и узнаёт, что долг стоит дороже золота."
        ),
        pages=624,
        binding="Твёрдый переплёт, тиснение золотом",
    ),
    Book(
        id="greenmarch",
        title="Волки Зелёного Предела",
        author="Корвин Дэйл",
        price=1290,
        genre="folk",
        blurb=(
            "Трое наследников получают лес, который помнит каждое "
            "нарушенное под его кронами обещание."
        ),
        pages=488,
        binding="Твёрдый переплёт, ляссе",
    ),
    Book(
        id="alchemist-son",
        title="Сын последнего алхимика",
        author="Изольда Фарроу",
        price=1190,
        genre="dark",
        blurb=(
            "Он умеет превращать свинец в золото, но не горе — в покой. "
            "Тихая и разрушительная история о наследстве."
        ),
        pages=392,
        binding="Твёрдый переплёт, обрез с напылением",
    ),
    Book(
        id="sunken-throne",
        title="Соль и затонувший трон",
        author="Петра Волниск",
        price=1590,
        genre="dark",
        blurb=(
            "Утонувшее королевство пробуждается, и ныряльщица, разбудившая его, "
            "должна долг старше собственного имени."
        ),
        pages=712,
        binding="Твёрдый переплёт, карта-форзац",
    ),
    Book(
        id="ashwold-cycle",
        title="Ашволдский цикл. Том I",
        author="Марен Искавик",
        price=1890,
        genre="epic",
        blurb=(
            "Первый том хроники о войне домов, где каждая победа "
            "оплачена чьей-то памятью."
        ),
        pages=840,
        binding="Коллекционное издание, футляр",
    ),
    Book(
        id="hollow-hymns",
        title="Гимны пустых холмов",
        author="Дэйра Кессель",
        price=1090,
        genre="folk",
        blurb=(
            "Сборник преданий о существах, что живут на границе "
            "между деревней и туманом."
        ),
        pages=336,
        binding="Мягкий переплёт, иллюстрации",
    ),
]

BOOKS_BY_ID: dict[str, Book] = {book.id: book for book in BOOKS}
GENRES_BY_ID: dict[str, Genre] = {genre.id: genre for genre in GENRES}


def books_in_genre(genre_id: str) -> list[Book]:
    return [book for book in BOOKS if book.genre == genre_id]
