"""
Help command for Poke Cards bot
"""
import discord
from discord.ext import commands

class HelpCommands(commands.Cog):
    """Help command"""
    
    def __init__(self, bot):
        self.bot = bot
    
    @discord.app_commands.command(name="help", description="Show available commands")
    async def help_command(self, interaction: discord.Interaction):
        """Show help message"""
        embed = discord.Embed(
            title="🃏 Poke Cards Bot - Help",
            description="A Pokemon card game bot where you can collect cards with real abilities!",
            color=discord.Color.blue()
        )
        
        embed.add_field(
            name="📦 Pack Commands",
            value="`/pack` - Open a pack of cards\n`/buy` - Buy a pack (50 coins)",
            inline=False
        )
        
        embed.add_field(
            name="🎁 Daily Rewards",
            value="`/daily` - Claim your daily coins and packs",
            inline=False
        )
        
        embed.add_field(
            name="📚 Collection Commands",
            value="`/collection` - View your card collection\n`/card [name]` - View card details\n`/inventory` - View your packs and coins",
            inline=False
        )
        
        embed.add_field(
            name="💡 Tips",
            value="• Claim `/daily` every day for rewards and streak bonuses\n• Open packs with `/pack` to collect cards\n• Each card has authentic Pokemon TCG abilities\n• Save up coins to buy more packs!",
            inline=False
        )
        
        embed.set_footer(text="Pokemon is a trademark of Nintendo, Game Freak, and The Pokemon Company")
        
        await interaction.response.send_message(embed=embed)

async def setup(bot):
    await bot.add_cog(HelpCommands(bot))
