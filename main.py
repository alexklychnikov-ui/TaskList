import asyncio

from aiogram import Bot, Dispatcher

from bot.config import load_config
from bot.db.core import init_db
from bot.routers import register_routers


async def main() -> None:
    """Entry point: prepare the bot and start polling."""
    # Load secrets and runtime options (Telegram token, etc.).
    config = load_config()
    # Ensure the SQLite database file and tables exist before we talk to users.
    await init_db()

    # Create bot and dispatcher objects that aiogram uses to process updates.
    bot = Bot(token=config.bot_token)
    dp = Dispatcher()

    # Plug all routers (command handlers) into the dispatcher.
    register_routers(dp)

    # Start long-polling loop. This call blocks until the bot is stopped.
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())

