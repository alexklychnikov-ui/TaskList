from __future__ import annotations

import asyncio
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import List

import aiosqlite


ROOT_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT_DIR / "data"
DB_PATH = DATA_DIR / "tasks.db"

_DB_LOCK = asyncio.Lock()


@dataclass
class Task:
    """Simple container for a task row."""

    id: int
    text: str
    user: str
    created_at: str


async def init_db() -> None:
    """Create the database and the tasks table if they do not exist yet."""
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute(
            """
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                text TEXT NOT NULL,
                user TEXT NOT NULL,
                created_at TEXT NOT NULL
            );
            """
        )
        await db.commit()


async def add_task(text: str, user: str) -> None:
    """Add a new task row to the database."""
    when = datetime.utcnow().isoformat(timespec="seconds")

    async with _DB_LOCK:
        async with aiosqlite.connect(DB_PATH) as db:
            await db.execute(
                "INSERT INTO tasks (text, user, created_at) VALUES (?, ?, ?);",
                (text, user, when),
            )
            await db.commit()


async def fetch_tasks() -> List[Task]:
    """Fetch all tasks from the database ordered by creation time."""
    async with _DB_LOCK:
        async with aiosqlite.connect(DB_PATH) as db:
            db.row_factory = aiosqlite.Row
            cursor = await db.execute("SELECT id, text, user, created_at FROM tasks ORDER BY id;")
            rows = await cursor.fetchall()

    return [
        Task(
            id=row["id"],
            text=row["text"],
            user=row["user"],
            created_at=row["created_at"],
        )
        for row in rows
    ]

