import logging
import os
from dataclasses import dataclass

from dotenv import load_dotenv

load_dotenv()


@dataclass(frozen=True)
class Config:
    bot_token: str
    admin_id: int | None
    shop_name: str
    currency: str
    proxy: str | None


def load_config() -> Config:
    token = os.getenv("BOT_TOKEN")
    if not token:
        raise RuntimeError(
            "BOT_TOKEN не найден. Скопируйте .env.example в .env и впишите токен от @BotFather."
        )

    admin_raw = (os.getenv("ADMIN_ID") or "").strip()
    admin_id: int | None = None
    if admin_raw:
        if admin_raw.lstrip("-").isdigit():
            admin_id = int(admin_raw)
        else:
            logging.warning(
                "ADMIN_ID=%r не число — уведомления о заказах отключены. "
                "Укажите числовой Telegram ID (узнать можно у @userinfobot).",
                admin_raw,
            )

    return Config(
        bot_token=token,
        admin_id=admin_id,
        shop_name=os.getenv("SHOP_NAME", "Wyrmhold Press"),
        currency=os.getenv("CURRENCY", "₽"),
        proxy=(os.getenv("PROXY_URL") or "").strip() or None,
    )
