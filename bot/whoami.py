"""
/whoami — debug command to inspect exactly what Telegram tells us
about the sender. Useful for confirming user identification works
correctly before wiring in CRM/RAG logic.
"""

from telethon import events
from services.user_context import get_or_create_session, get_history


def register_whoami(client):

    @client.on(events.NewMessage(pattern="/whoami"))
    async def whoami_handler(event):
        user_id = event.sender_id
        chat_id = event.chat_id
        sender = await event.get_sender()

        username = sender.username or "None"
        full_name = f"{sender.first_name or ''} {sender.last_name or ''}".strip() or "None"
        is_bot = getattr(sender, "bot", False)
        is_private = event.is_private  # True if this is a 1-on-1 DM, False if group/channel

        # ensure session exists so we can report history length too
        get_or_create_session(user_id, username=sender.username, full_name=sender.first_name)
        history_len = len(get_history(user_id))

        info = (
            "**Who you are (per Telegram):**\n"
            f"User ID: `{user_id}`\n"
            f"Chat ID: `{chat_id}`\n"
            f"Username: @{username}\n"
            f"Full name: {full_name}\n"
            f"Is bot account: {is_bot}\n"
            f"Is private chat: {is_private}\n"
            f"Stored conversation history length: {history_len}"
        )

        await event.reply(info)