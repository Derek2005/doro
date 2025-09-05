import os
import asyncio
from telethon import TelegramClient, events
from telethon.sessions import StringSession
from telethon.errors import (
    ChannelPrivateError,
    ChatAdminRequiredError,
    UsernameInvalidError,
    UsernameNotOccupiedError
)

# Load credentials from environment variables
API_ID = int(os.environ['API_ID'])
API_HASH = os.environ['API_HASH']
SESSION_STRING = os.environ['SESSION_STRING']
SOURCE = int(os.environ['SOURCE_CHAT_ID'])
DEST = int(os.environ['DEST_CHAT_ID'])
FORWARD_MODE = os.environ.get('FORWARD_MODE', 'copy')

client = TelegramClient(StringSession(SESSION_STRING), API_ID, API_HASH)

@client.on(events.NewMessage(chats=SOURCE))
async def handler(event):
    try:
        if FORWARD_MODE == "copy":
            await client.send_message(DEST, event.message)
        else:
            await event.message.forward_to(DEST)
    except (ChannelPrivateError, ChatAdminRequiredError, UsernameInvalidError, UsernameNotOccupiedError) as e:
        print(f"Error forwarding message: {e}")

async def main():
    await client.start()  # It connects with session string
    print("Bot is running...")
    await client.run_until_disconnected()

if __name__ == "__main__":
    asyncio.run(main())