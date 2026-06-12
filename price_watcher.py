#!/usr/bin/env python3
"""
Price & Keyword Watcher - Telegram Alert Bot
Watches a web page and alerts you on Telegram when the page changes.
Great for: price drops, "back in stock" alerts, any webpage change.

Setup:
  1. Set your bot token and chat id below
  2. Add the pages to watch
  3. Run: python3 price_watcher.py
"""

import os
import time
import requests
from datetime import datetime

# CONFIG
BOT_TOKEN = os.environ.get("WATCH_BOT_TOKEN", "PUT_YOUR_BOT_TOKEN_HERE")
CHAT_ID = os.environ.get("WATCH_CHAT_ID", "PUT_YOUR_CHAT_ID_HERE")

WATCHES = [
    {"name": "Example Product", "url": "https://example.com", "track": "price"},
]

CHECK_INTERVAL = 300   # 5 minutes
TIMEOUT = 15


def send_telegram(message):
    if "PUT_YOUR" in BOT_TOKEN or "PUT_YOUR" in CHAT_ID:
        print(f"[!] Set BOT_TOKEN and CHAT_ID first. Message: {message}")
        return
    try:
        requests.post(
            f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage",
            json={"chat_id": CHAT_ID, "text": message, "parse_mode": "HTML"},
            timeout=10,
        )
    except Exception as e:
        print(f"[!] Telegram failed: {e}")


def fetch_page(url):
    try:
        r = requests.get(url, timeout=TIMEOUT, headers={"User-Agent": "Mozilla/5.0"})
        return r.text if r.status_code == 200 else None
    except Exception:
        return None


def main():
    print("=== Price & Keyword Watcher Started ===")
    print(f"Watching {len(WATCHES)} page(s) every {CHECK_INTERVAL}s\n")
    send_telegram(f"Watcher Started. Tracking {len(WATCHES)} page(s).")

    last_seen = {}
    for w in WATCHES:
        content = fetch_page(w["url"])
        last_seen[w["url"]] = len(content) if content else 0

    while True:
        for w in WATCHES:
            content = fetch_page(w["url"])
            now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            if content is None:
                print(f"[{now}] {w['name']} - could not load")
                continue
            fingerprint = len(content)
            previous = last_seen.get(w["url"], 0)
            if previous and fingerprint != previous:
                print(f"[{now}] CHANGE: {w['name']}")
                send_telegram(
                    f"PAGE CHANGED\n{w['name']}\n{w['url']}\n"
                    f"Something updated (possibly the {w['track']}).\n{now}"
                )
                last_seen[w["url"]] = fingerprint
            else:
                print(f"[{now}] {w['name']} - no change")
        time.sleep(CHECK_INTERVAL)


if __name__ == "__main__":
    main()
