"""Configuration loading for the Notes Bot."""
import os
from dataclasses import dataclass

from dotenv import load_dotenv

load_dotenv()


@dataclass(frozen=True)
class Config:
    bot_token: str
    db_path: str


def load_config() -> Config:
    token = os.getenv("BOT_TOKEN")
    if not token:
        raise RuntimeError(
            "BOT_TOKEN is not set. Copy .env to .env and add your token."
        )
    db_path = os.getenv("DB_PATH", "notes.db")
    return Config(bot_token=token, db_path=db_path)