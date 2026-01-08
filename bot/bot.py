"""
Main bot instance for Poke Cards
"""
import discord
from discord.ext import commands
import os

class PokeCardsBot(commands.Bot):
    """Main bot class for Poke Cards"""
    
    def __init__(self):
        intents = discord.Intents.default()
        intents.message_content = True
        intents.members = True
        
        super().__init__(
            command_prefix="/",
            intents=intents,
            help_command=None
        )
    
    async def setup_hook(self):
        """Load cogs when bot starts"""
        # Load all command files
        for filename in os.listdir("bot/commands"):
            if filename.endswith(".py") and not filename.startswith("__"):
                await self.load_extension(f"bot.commands.{filename[:-3]}")
        
        # Sync app commands
        try:
            synced = await self.tree.sync()
            print(f"Synced {len(synced)} command(s)")
        except Exception as e:
            print(f"Failed to sync commands: {e}")
        
        print("Bot commands loaded successfully!")
    
    async def on_ready(self):
        """Called when bot is ready"""
        print(f"{self.user} has connected to Discord!")
        print(f"Bot is in {len(self.guilds)} guild(s)")
        await self.change_presence(
            activity=discord.Game(name="Pokemon Cards | /help")
        )
