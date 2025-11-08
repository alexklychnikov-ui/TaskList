from aiogram import Dispatcher

from .tasks import tasks_router


def register_routers(dp: Dispatcher) -> None:
    """Register all routers in one place."""
    dp.include_router(tasks_router)

