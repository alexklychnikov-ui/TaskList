from __future__ import annotations

import csv
import io

from aiogram import F, Router
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.types import BufferedInputFile, Message

from bot.db.core import Task, add_task, fetch_tasks
from bot.keyboards.common import main_keyboard

tasks_router = Router()


class AddTaskState(StatesGroup):
    """FSM states for task creation."""

    waiting_for_text = State()


@tasks_router.message(Command("start"))
async def cmd_start(message: Message) -> None:
    """Greet the user and show the main keyboard."""
    await message.answer(
        "Привет! Я помогу команде собирать задачи в общий список.\n"
        "Команды: /add, /list, /list_csv.",
        reply_markup=main_keyboard(),
    )


@tasks_router.message(Command("add"))
async def cmd_add(message: Message, state: FSMContext) -> None:
    """Ask the user to describe a task and remember that we expect the text."""
    await state.set_state(AddTaskState.waiting_for_text)
    await message.answer("Напиши текст задачи одним сообщением.")


@tasks_router.message(AddTaskState.waiting_for_text, F.text)
async def handle_task_text(message: Message, state: FSMContext) -> None:
    """Save the provided task text and finish the state."""
    author = message.from_user.username or message.from_user.full_name or "Unknown"
    await add_task(text=message.text.strip(), user=author)
    await state.clear()
    await message.answer("Задача добавлена! Спасибо.")


@tasks_router.message(AddTaskState.waiting_for_text)
async def handle_non_text(message: Message) -> None:
    """Ask the user to send plain text while we wait for a task."""
    await message.answer("Пока что я жду текст задачи, пожалуйста пришли слова.")


@tasks_router.message(Command("list"))
async def cmd_list(message: Message) -> None:
    """Send all tasks in plain text."""
    tasks = await fetch_tasks()
    if not tasks:
        await message.answer("Список задач пуст. Добавь первую через /add.")
        return

    lines = [format_task_line(task) for task in tasks]
    await message.answer("Текущие задачи:\n" + "\n".join(lines))


@tasks_router.message(Command("list_csv"))
async def cmd_list_csv(message: Message) -> None:
    """Send all tasks as a CSV file."""
    tasks = await fetch_tasks()
    if not tasks:
        await message.answer("Список задач пуст, CSV пока нечего высылать.")
        return

    csv_bytes = build_csv(tasks)
    file = BufferedInputFile(csv_bytes, filename="tasks.csv")
    await message.answer_document(file, caption="Свежий CSV со всеми задачами.")


def format_task_line(task: Task) -> str:
    """Friendly helper for plain text formatting."""
    return f"#{task.id} — {task.text} (от {task.user}, {task.created_at})"


def build_csv(tasks: list[Task]) -> bytes:
    """Convert task list to CSV bytes ready for sending."""
    buffer = io.StringIO()
    writer = csv.writer(buffer)
    writer.writerow(["id", "text", "user", "created_at"])
    for task in tasks:
        writer.writerow([task.id, task.text, task.user, task.created_at])

    return buffer.getvalue().encode("utf-8")

