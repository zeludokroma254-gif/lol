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


def load_config() -> Config:
    token = os.getenv("BOT_TOKEN")
    if not token:
        raise RuntimeError(
            "BOT_TOKEN не найден. Скопируйте .env.example в .env и впишите токен от @BotFather."
        )

    admin_raw = os.getenv("ADMIN_ID")

    return Config(
        bot_token=token,
        admin_id=int(admin_raw) if admin_raw else None,
        shop_name=os.getenv("SHOP_NAME", "Wyrmhold Press"),
        currency=os.getenv("CURRENCY", "₽"),
    )
