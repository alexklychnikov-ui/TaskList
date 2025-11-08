# Telegram Task List Bot

Небольшой бот на `aiogram` для командной трекерной доски: добавляет задачи, показывает список и отдаёт его как CSV.

## Возможности

- `/start` — приветствие + клавиатура с основными командами.
- `/add` → бот ждёт одно сообщение и сохраняет задачу в SQLite (`tasks.db`).
- `/list` — список задач в тексте.
- `/list_csv` — выгружает `tasks.csv` с колонками `id`, `text`, `user`, `created_at`.

## Быстрый старт

```powershell
git clone https://example.com/your-repo.git
cd TaskList
python -m venv .venv
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### Настройка токена

```powershell
setx TELEGRAM_BOT_TOKEN "123456:ABCDEF"
```

Перезапусти терминал, чтобы переменная окружения подхватилась (или экспортируй через `$env:BOT_TOKEN="..."` на текущую сессию).

Либо создай файл `.env` рядом с `main.py`:

```
TELEGRAM_BOT_TOKEN=123456:ABCDEF
```

При запуске бот сам подхватит переменную из файла.

### Запуск

```powershell
python main.py
```

## Структура

- `main.py` — входная точка, подхватывает конфиг, инициализирует БД и роутеры.
- `bot/config.py` — чтение `BOT_TOKEN`.
- `bot/db/core.py` — асинхронный слой работы с SQLite.
- `bot/routers/` — хэндлеры команд и конечный автомат для `/add`.
- `bot/keyboards/` — клавиатуры aiogram.

## Минимальные требования

- Python 3.13+
- `aiogram==3.22.0`
- `aiosqlite==0.19.0`

## Дальнейшие апдейты (идеи)

- Разделение задач по чатам/проектам.
- Напоминания через `aiogram` background jobs.
- Интеграция с внешними таск-трекерами через webhooks.

