from bot.client import client, BOT_TOKEN
from bot.handlers import register_handlers

def main():
    register_handlers(client)
    client.start(bot_token=BOT_TOKEN)  # <-- bot login instead of phone
    print("Bot is running. Press Ctrl+C to stop.")
    client.run_until_disconnected()

if __name__ == "__main__":
    main()