# Notes Bot

A simple Telegram bot for storing personal notes, built with **Python**, **aiogram 3.x**, and **SQLite**.

Each user's notes are stored separately and are private to that user.

## Features

- `/add <text>` — add a new note
- `/list` — view all your saved notes
- `/delete <id>` — delete a note by its id
- `/start`, `/help` — usage info

Notes are numbered per user (your first note is `#1`, etc.), so the ids you delete by are simple and predictable.

## Project structure

```
notes_bot/
├── bot.py            # entry point: starts the bot
├── config.py         # loads BOT_TOKEN and DB_PATH from .env
├── database.py       # SQLite data layer (async, per-user isolation)
├── handlers.py       # command handlers
├── init_db.py        # standalone DB initialization script
├── requirements.txt
├── .env.example
└── README.md
```

## Setup

1. **Clone / unzip** the project and enter the folder:
   ```bash
   cd notes_bot
   ```

2. **Create a virtual environment** and install dependencies:
   ```bash
   python -m venv venv
   source venv/bin/activate      # on Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

3. **Get a bot token** from [@BotFather](https://t.me/BotFather) in Telegram
   (`/newbot`), then create your `.env` file:
   ```bash
   cp .env .env
   ```
   Open `.env` and paste your token into `BOT_TOKEN`.

4. **Initialize the database** (optional — the bot also does this on startup):
   ```bash
   python init_db.py
   ```

## Launch

```bash
python bot.py
```

You should see `Bot is starting...` in the logs. Open your bot in Telegram
and send `/start`.

## Notes

- The database file (`notes.db` by default) is created automatically.
- Basic error handling is included for empty/invalid input and unknown commands.
- Tested with Python 3.11+ and aiogram 3.13.