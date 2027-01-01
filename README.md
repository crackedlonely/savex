# savex — Timed Photo Saver for Telegram

savex automatically saves timed (self-destructing) photos and other media from Telegram chats before they disappear. It uses the [Telethon](https://docs.telethon.dev/) library, downloads media locally, and forwards it to your Saved Messages as original files without compression.

## Features

* Automatically saves incoming timed/self-destructing media — no command needed.
* Reply to any media with `.savex` to save it manually.
* Files are kept in `downloads/` and forwarded to Saved Messages as originals.
* Works with photos, videos, voice messages, video notes, and documents.

## Requirements

* Python 3.9+
* A Telegram API ID and hash from [my.telegram.org](https://my.telegram.org)

## Setup

```bash
git clone https://github.com/crackedlonely/savex.git
cd savex
cp .env.example .env   # then fill in API_ID and API_HASH
pip install -r requirements.txt
python3 savex.py
```

Or just run `./run.sh` (Linux/macOS/Termux) or `run.bat` (Windows) — it creates `.env` for you on first run.

## Configuration

| Variable | Default | Meaning |
|---|---|---|
| `API_ID` | — | Your Telegram API ID |
| `API_HASH` | — | Your Telegram API hash |
| `HANDLER` | `.savex` | Command you reply with to save media manually |
| `AUTO_SAVE_TIMED` | `true` | Automatically save timed media |

## License

MIT — see [LICENSE](LICENSE).
