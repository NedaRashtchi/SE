# Bot ID: @nedasebot
# Simple Bale bot: replies to every message with a random emoji.
# No external packages needed (standard library only).

import json
import os
import random
import time
import urllib.request


TOKEN = os.environ.get("BALE_BOT_TOKEN", "1084307737:u-cleCu3Ncujoxg7i9fMiDyGAs_j8-sQAoo")

BASE_URL = f"https://tapi.bale.ai/bot{TOKEN}"

EMOJIS = [
    "😀", "😂", "🥰", "😎", "🤩", "😍", "🤗", "😇",
    "👍", "👏", "🙌", "🔥", "✨", "🌹", "🌸", "💙",
    "❤️", "🎉", "🌟", "😜", "🤔", "😅", "🥳", "🫶",
]

def api(method, **params):
    # Send a request to the Bale API and return the parsed JSON
    data = json.dumps(params).encode("utf-8")
    request = urllib.request.Request(
        f"{BASE_URL}/{method}",
        data=data,
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(request, timeout=45) as response:
        return json.loads(response.read().decode("utf-8"))


def send_message(chat_id, text):
    try:
        api("sendMessage", chat_id=chat_id, text=text)
    except Exception as e:
        print(f"[send error] {e}")


def handle_update(update):
    message = update.get("message")
    if not message:
        return

    chat_id = message["chat"]["id"]
    text = message.get("text", "")

    if text.startswith("/start"):
        send_message(chat_id, "سلام! 👋 هر چی بفرستی، با ایموجی جوابت رو می‌دم 😄")
    else:
        send_message(chat_id, random.choice(EMOJIS))


def main():
    if TOKEN == "PUT_YOUR_TOKEN_HERE":
        print("Set your bot token first (in this file or BALE_BOT_TOKEN).")
        return

    print("Bot is running... (Ctrl+C to stop)")
    offset = None

    while True:
        try:
            params = {"timeout": 30}
            if offset is not None:
                params["offset"] = offset

            data = api("getUpdates", **params)

            for update in data.get("result", []):
                offset = update["update_id"] + 1
                handle_update(update)

        except KeyboardInterrupt:
            print("\nBot stopped.")
            break
        except Exception as e:
            # Network error: wait and retry
            print(f"[error] {e} - retrying in 5s...")
            time.sleep(5)


if __name__ == "__main__":
    main()