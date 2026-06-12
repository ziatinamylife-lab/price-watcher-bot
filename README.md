# Price & Keyword Watcher — Telegram Alert Bot

Get an instant Telegram alert when a web page changes — a price drops, an item comes back in stock, or any content you care about updates. Stop refreshing pages manually.

## Features

- 🔔 Instant Telegram alert when a watched page changes
- 💰 Great for price-drop and "back in stock" notifications
- 🌐 Watch multiple pages at once
- ⚡ Lightweight — runs on any server or computer
- ⚙️ Simple setup, no database needed

## Setup

1. **Create a Telegram bot:** Message [@BotFather](https://t.me/BotFather), send `/newbot`, copy the token.
2. **Get your chat ID:** Message [@userinfobot](https://t.me/userinfobot).
3. **Configure:** Open `price_watcher.py` and set your token, chat ID, and the pages to watch.
4. **Run:**
## Configuration

```python
WATCHES = [
    {"name": "My Product", "url": "https://shop.com/item", "track": "price"},
]

CHECK_INTERVAL = 300   # seconds between checks
```

## License

MIT — free to use and modify.

---

*Built by a freelance automation developer. Need a custom bot for your business? Get in touch.*
