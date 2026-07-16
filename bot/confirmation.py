from telethon import events, Button


def register_confirmation(client):

    @client.on(events.NewMessage(pattern="/hi"))
    async def hi_handler(event):
        await event.reply(
            "Do you want to continue?",
            buttons=[
                [Button.inline("Yes", data="confirm_yes"),
                 Button.inline("No", data="confirm_no")]
            ]
        )

    @client.on(events.CallbackQuery(data=b"confirm_yes"))
    async def confirm_yes_handler(event):
        await event.answer("Confirmed!", alert=True)
        await event.edit("You clicked Yes ✅")

    @client.on(events.CallbackQuery(data=b"confirm_no"))
    async def confirm_no_handler(event):
        await event.answer("Cancelled", alert=True)
        await event.edit("You clicked No ❌")