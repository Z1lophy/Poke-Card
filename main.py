"""
Poke Cards - Pokemon Card Game Bot
Main entry point for the Discord bot
"""
import asyncio
import os
import sys
from bot.bot import PokeCardsBot
from config import DISCORD_TOKEN

async def main():
    """Initialize and run the bot"""
    if not DISCORD_TOKEN:
        print("Error: DISCORD_TOKEN not found in environment variables!")
        print("Please create a .env file with your Discord bot token.")
        sys.exit(1)
    
    bot = PokeCardsBot()
    try:
        await bot.start(DISCORD_TOKEN)
    except KeyboardInterrupt:
        print("\nShutting down bot...")
        await bot.close()

if __name__ == "__main__":
    # Create necessary directories
    os.makedirs("data/users", exist_ok=True)
    
    asyncio.run(main())
