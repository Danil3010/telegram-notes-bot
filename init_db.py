"""Standalone database initialization script."""
import asyncio

from config import load_config
from database import Database


async def main() -> None:
    config = load_config()
    db = Database(config.db_path)
    await db.init()
    print(f"Database initialized at: {config.db_path}")


if __name__ == "__main__":
    asyncio.run(main())