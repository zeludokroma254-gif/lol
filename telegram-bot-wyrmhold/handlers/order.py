import random
import string

from aiogram import F, Router
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.types import CallbackQuery, Message

import cart
import keyboards as kb
import texts
from catalog import BOOKS_BY_ID
from config import load_config

router = Router()
config = load_config()


class Order(StatesGroup):
    name = State()
    phone = State()
    address = State()
    confirm = State()


def _order_id() -> str:
    return "WH-" + "".join(random.choices(string.digits, k=6))


@router.callback_query(F.data == "order:start")
async def start_order(callback: CallbackQuery, state: FSMContext) -> None:
    if cart.is_empty(callback.from_user.id):
        await callback.answer("Корзина пуста", show_alert=True)
        return

    await state.set_state(Order.name)
    await callback.message.answer(texts.ASK_NAME)
    await callback.answer()


@router.message(Order.name)
async def got_name(message: Message, state: FSMContext) -> None:
    await state.update_data(name=message.text.strip())
    await state.set_state(Order.phone)
    await message.answer(texts.ASK_PHONE)


@router.message(Order.phone)
async def got_phone(message: Message, state: FSMContext) -> None:
    await state.update_data(phone=message.text.strip())
    await state.set_state(Order.address)
    await message.answer(texts.ASK_ADDRESS)


@router.message(Order.address)
async def got_address(message: Message, state: FSMContext) -> None:
    await state.update_data(address=message.text.strip())
    data = await state.get_data()

    await state.set_state(Order.confirm)
    await message.answer(
        texts.order_summary(
            message.from_user.id, data["name"], data["phone"], data["address"]
        ),
        reply_markup=kb.confirm_order_kb(),
    )


@router.callback_query(Order.confirm, F.data == "order:confirm")
async def confirm_order(callback: CallbackQuery, state: FSMContext) -> None:
    user_id = callback.from_user.id
    data = await state.get_data()
    order_id = _order_id()

    if config.admin_id:
        lines = [f"🔔 Новый заказ <code>{order_id}</code>", ""]
        for book_id, qty in cart.items(user_id).items():
            book = BOOKS_BY_ID[book_id]
            lines.append(f"• {book.title} × {qty}")
        lines += [
            "",
            f"Имя: {data['name']}",
            f"Телефон: {data['phone']}",
            f"Адрес: {data['address']}",
            f"Сумма: {cart.total_price(user_id)} ₽",
            f"Клиент: @{callback.from_user.username or user_id}",
        ]
        await callback.bot.send_message(config.admin_id, "\n".join(lines))

    cart.clear(user_id)
    await state.clear()

    await callback.message.edit_text(texts.order_done(order_id))
    await callback.answer("Заказ отправлен")


@router.callback_query(Order.confirm, F.data == "order:cancel")
async def cancel_order(callback: CallbackQuery, state: FSMContext) -> None:
    await state.clear()
    await callback.message.edit_text(
        "Оформление отменено. Корзина сохранена.",
        reply_markup=kb.cart_kb(callback.from_user.id),
    )
    await callback.answer()
