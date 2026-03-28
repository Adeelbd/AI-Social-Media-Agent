import discord
import asyncio
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

DISCORD_TOKEN = os.getenv("DISCORD_TOKEN")
CHANNEL_ID = int(os.getenv("CHANNEL_ID"))


async def post_to_discord(title, content):
    intents = discord.Intents.default()
    client = discord.Client(intents=intents)

    @client.event
    async def on_ready():
        print(f"Logged in as {client.user}")

        channel = client.get_channel(CHANNEL_ID)

        if channel:
            await channel.send(f"**{title}**\n{content}")
            print("Message sent successfully!")
        else:
            print("Channel not found!")

        await client.close()

    await client.start(DISCORD_TOKEN)


# Optional test run
if __name__ == "__main__":
    asyncio.run(post_to_discord("Test Title", "This is a test post from AI agent"))