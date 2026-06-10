"""Command handlers for the Notes Bot."""
from aiogram import F, Router
from aiogram.filters import Command, CommandObject, CommandStart
from aiogram.types import Message
from aiogram.utils.markdown import hbold

from database import Database

router = Router()

HELP_TEXT = (
    f"{hbold('📝 Notes Bot')}\n\n"
    "Store your personal notes. Commands:\n\n"
    f"{hbold('/add')} &lt;text&gt; — add a new note\n"
    f"{hbold('/list')} — show all your notes\n"
    f"{hbold('/delete')} &lt;id&gt; — delete a note by its id\n"
    f"{hbold('/help')} — show this message\n\n"
    "Your notes are private and visible only to you."
)


@router.message(CommandStart())
async def cmd_start(message: Message) -> None:
    await message.answer(HELP_TEXT)


@router.message(Command("help"))
async def cmd_help(message: Message) -> None:
    await message.answer(HELP_TEXT)


@router.message(Command("add"))
async def cmd_add(message: Message, command: CommandObject, db: Database) -> None:
    text = (command.args or "").strip()
    if not text:
        await message.answer(
            "Please provide note text.\nExample: <code>/add Buy milk</code>"
        )
        return
    note_id = await db.add_note(message.from_user.id, text)
    await message.answer(f"✅ Note saved with id {hbold(str(note_id))}.")


@router.message(Command("list"))
async def cmd_list(message: Message, db: Database) -> None:
    notes = await db.get_notes(message.from_user.id)
    if not notes:
        await message.answer("You have no notes yet. Add one with /add.")
        return
    lines = [hbold("Your notes:") + "\n"]
    for note_id, text, _created_at in notes:
        lines.append(f"{hbold(f'#{note_id}')} — {text}")
    await message.answer("\n".join(lines))


@router.message(Command("delete"))
async def cmd_delete(message: Message, command: CommandObject, db: Database) -> None:
    arg = (command.args or "").strip()
    if not arg:
        await message.answer(
            "Please provide a note id.\nExample: <code>/delete 3</code>"
        )
        return
    try:
        note_id = int(arg)
    except ValueError:
        await message.answer("Note id must be a number. Example: <code>/delete 3</code>")
        return
    deleted = await db.delete_note(message.from_user.id, note_id)
    if deleted:
        await message.answer(f"🗑 Note #{note_id} deleted.")
    else:
        await message.answer(f"No note with id {note_id} found.")


@router.message(F.text)
async def fallback(message: Message) -> None:
    await message.answer("Unknown command. Send /help to see what I can do.")