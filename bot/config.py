import os
from dataclasses import dataclass
from pathlib import Path


@dataclass
class Config:
    """Typed container for configuration values."""

    bot_token: str


def load_config() -> Config:
    """
    Load config from environment variables or a local `.env` file.

    Expected variables:
      TELEGRAM_BOT_TOKEN: Telegram bot token from @BotFather.
    """
    _load_env_file_if_needed()
    bot_token = os.getenv("TELEGRAM_BOT_TOKEN")
    if not bot_token:
        raise RuntimeError("TELEGRAM_BOT_TOKEN is missing. Set it before running the bot.")

    return Config(bot_token=bot_token)


def _load_env_file_if_needed() -> None:
    """
    Populate os.environ with values from `.env` if they are not set yet.

    Простая ручная загрузка без внешних зависимостей: читаем строку вида
    KEY=value, игнорируем пустые строки и комментарии.
    """
    env_path = Path(__file__).resolve().parent.parent / ".env"
    if not env_path.exists():
        return

    with env_path.open("r", encoding="utf-8") as env_file:
        for raw_line in env_file:
            line = raw_line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue

            key, value = line.split("=", 1)
            key = key.strip()
            value = value.strip().strip('"').strip("'")

            # Do not overwrite values that are already defined in the environment.
            os.environ.setdefault(key, value)

