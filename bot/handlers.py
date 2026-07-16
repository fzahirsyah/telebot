from telethon import events
from bot.confirmation import register_confirmation
from bot.whoami import register_whoami
from services.user_context import get_or_create_session, add_message, get_history, clear_history


def register_handlers(client):

    @client.on(events.NewMessage(pattern="/start"))
    async def start_handler(event):
        user_id = event.sender_id
        sender = await event.get_sender()
        get_or_create_session(user_id, username=sender.username, full_name=sender.first_name)

        await event.reply("Hey! I'm alive and running. Try /ping, /hi, /whoami, or just chat with me.")

    @client.on(events.NewMessage(pattern="/ping"))
    async def ping_handler(event):
        await event.reply("pong")

    @client.on(events.NewMessage(pattern="/reset"))
    async def reset_handler(event):
        user_id = event.sender_id
        clear_history(user_id)
        await event.reply("Your conversation history has been cleared.")

    @client.on(events.NewMessage(pattern="/ask (.*)"))
    async def ask_handler(event):
        user_id = event.sender_id
        sender = await event.get_sender()

        get_or_create_session(user_id, username=sender.username, full_name=sender.first_name)

        user_text = event.pattern_match.group(1)
        add_message(user_id, "user", user_text)

        history = get_history(user_id)

        # --- LLM call goes here later ---
        reply_text = f"(no LLM connected yet) You said: {user_text}\nHistory length: {len(history)}"
        # ---------------------------------

        add_message(user_id, "assistant", reply_text)
        await event.reply(reply_text)

    @client.on(events.NewMessage(pattern="hello"))
    async def hello_handler(event):
        await event.reply("Hello to you too!")

    register_confirmation(client)
    register_whoami(client)