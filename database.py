"""SQLite data layer for the Notes Bot.

Each user's notes are isolated by their Telegram user_id.
Note IDs shown to the user are per-user sequential numbers, not the
global database primary key, so each user sees their own 1, 2, 3...
"""
import aiosqlite

CREATE_TABLE_SQL = """
CREATE TABLE IF NOT EXISTS notes (
    id        INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id   INTEGER NOT NULL,
    user_note_id INTEGER NOT NULL,
    text      TEXT NOT NULL,
    created_at TEXT NOT NULL DEFAULT (datetime('now')),
    UNIQUE(user_id, user_note_id)
);
"""

CREATE_INDEX_SQL = """
CREATE INDEX IF NOT EXISTS idx_notes_user ON notes(user_id);
"""


class Database:
    def __init__(self, db_path: str):
        self._db_path = db_path

    async def init(self) -> None:
        """Create tables and indexes if they don't exist."""
        async with aiosqlite.connect(self._db_path) as db:
            await db.execute(CREATE_TABLE_SQL)
            await db.execute(CREATE_INDEX_SQL)
            await db.commit()

    async def add_note(self, user_id: int, text: str) -> int:
        """Add a note for a user. Returns the per-user note id."""
        async with aiosqlite.connect(self._db_path) as db:
            cursor = await db.execute(
                "SELECT COALESCE(MAX(user_note_id), 0) + 1 FROM notes WHERE user_id = ?",
                (user_id,),
            )
            (next_id,) = await cursor.fetchone()
            await db.execute(
                "INSERT INTO notes (user_id, user_note_id, text) VALUES (?, ?, ?)",
                (user_id, next_id, text),
            )
            await db.commit()
            return next_id

    async def get_notes(self, user_id: int) -> list[tuple[int, str, str]]:
        """Return list of (user_note_id, text, created_at) for a user."""
        async with aiosqlite.connect(self._db_path) as db:
            cursor = await db.execute(
                "SELECT user_note_id, text, created_at FROM notes "
                "WHERE user_id = ? ORDER BY user_note_id",
                (user_id,),
            )
            return await cursor.fetchall()

    async def delete_note(self, user_id: int, user_note_id: int) -> bool:
        """Delete a note by its per-user id. Returns True if a row was deleted."""
        async with aiosqlite.connect(self._db_path) as db:
            cursor = await db.execute(
                "DELETE FROM notes WHERE user_id = ? AND user_note_id = ?",
                (user_id, user_note_id),
            )
            await db.commit()
            return cursor.rowcount > 0