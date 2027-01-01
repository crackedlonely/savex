"""savex - save timed Telegram media before it disappears.

A small Telethon userbot:
  * timed / self-destructing media is saved automatically
  * reply to any media message with the handler command (default: .savex)
    to save it manually
Saved files go to downloads/ and are forwarded to Saved Messages
as original files (no compression).
"""

import os
import asyncio
from pathlib import Path

from dotenv import load_dotenv
from telethon import TelegramClient, events
from telethon.tl.types import MessageMediaPhoto, MessageMediaDocument

load_dotenv()

API_ID = os.getenv("API_ID")
API_HASH = os.getenv("API_HASH")
HANDLER = os.getenv("HANDLER", ".savex")
AUTO_SAVE_TIMED = os.getenv("AUTO_SAVE_TIMED", "true").lower() == "true"
DOWNLOAD_DIR = Path("downloads")

if not API_ID or not API_HASH:
    raise SystemExit("Set API_ID and API_HASH in your .env file first.")

DOWNLOAD_DIR.mkdir(exist_ok=True)
client = TelegramClient("savex", int(API_ID), API_HASH)


def is_timed(message) -> bool:
    """True when the media self-destructs after viewing."""
    media = message.media
    if isinstance(media, (MessageMediaPhoto, MessageMediaDocument)):
        return bool(getattr(media, "ttl_seconds", None))
    return False


async def save_media(message) -> Path | None:
    """Download the media and forward the original file to Saved Messages."""
    path = await message.download_media(file=DOWNLOAD_DIR)
    if not path:
        return None
    await client.send_file("me", path, caption="saved by savex")
    return Path(path)


@client.on(events.NewMessage(incoming=True))
async def auto_save(event):
    if AUTO_SAVE_TIMED and event.message.media and is_timed(event.message):
        await save_media(event.message)


@client.on(events.NewMessage(outgoing=True, pattern=rf"^{HANDLER}$"))
async def manual_save(event):
    if not event.is_reply:
        return
    replied = await event.get_reply_message()
    if replied and replied.media:
        await save_media(replied)
        await event.delete()


async def main():
    await client.start()
    print(f"savex is running. Reply to media with {HANDLER} to save it.")
    await client.run_until_disconnected()


if __name__ == "__main__":
    asyncio.run(main())
