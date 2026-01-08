"""
Pack-related commands for Poke Cards bot
"""
import discord
from discord.ext import commands
from utils.pack_manager import PackManager
from utils.user_manager import UserManager
from utils.card_manager import CardManager
from config import PACK_TYPES

class PackCommands(commands.Cog):
    """Commands for opening and buying packs"""
    
    def __init__(self, bot):
        self.bot = bot
    
    @discord.app_commands.command(name="pack", description="Open a pack of Pokemon cards")
    @discord.app_commands.describe(pack_type="Type of pack to open (standard, premium, elite, legendary)")
    async def open_pack(self, interaction: discord.Interaction, pack_type: str = "standard"):
        """Open a pack of cards"""
        user_id = interaction.user.id
        
        # Validate pack type
        if pack_type not in PACK_TYPES:
            pack_type = "standard"
        
        # Check if user has packs
        user_data = UserManager.get_user_data(user_id)
        packs_key = f"packs_{pack_type}"
        if user_data.get(packs_key, 0) <= 0 and user_data.get("packs", 0) <= 0:
            await interaction.response.send_message(
                f"❌ You don't have any packs! Use `/buy` to buy one or `/daily` to claim your daily reward.",
                ephemeral=True
            )
            return
        
        # Remove pack (check both old format and new format)
        if user_data.get(packs_key, 0) > 0:
            user_data[packs_key] = user_data.get(packs_key, 0) - 1
            UserManager.save_user_data(user_id, user_data)
        elif user_data.get("packs", 0) > 0:
            UserManager.remove_pack(user_id)
        
        # Open pack with specified type
        pack_cards = PackManager.open_pack(pack_type)
        
        # Add cards to user's collection
        for card in pack_cards:
            UserManager.add_card(user_id, card["id"], 1)
        
        # Get pack config
        pack_config = PACK_TYPES[pack_type]
        
        # Create embed for pack opening
        embed = discord.Embed(
            title=f"📦 {pack_config['name']} Opened!",
            description=f"{interaction.user.mention} opened a {pack_config['name']}!",
            color=discord.Color.gold()
        )
        
        # Add cards to embed with art
        for i, card in enumerate(pack_cards, 1):
            card_display = PackManager.format_card_display(card)
            rarity = card.get("rarity", "common")
            # Get rarity emoji using the static method
            rarity_emojis = {
                "common": "⚪",
                "uncommon": "🟢",
                "rare": "🔵",
                "ultra_rare": "🟣",
                "secret_rare": "⭐"
            }
            rarity_emoji = rarity_emojis.get(rarity, "⚪")
            art_url = PackManager.get_card_art_url(card)
            
            # Truncate if too long
            display_text = card_display[:1024] if len(card_display) > 1024 else card_display
            
            embed.add_field(
                name=f"{rarity_emoji} Card {i}: {card.get('name')}",
                value=display_text,
                inline=False
            )
            
            # Set thumbnail to first card's art
            if i == 1 and art_url:
                embed.set_thumbnail(url=art_url)
        
        remaining = user_data.get(packs_key, 0) or user_data.get("packs", 0)
        embed.set_footer(text=f"You have {remaining} pack(s) remaining")
        
        await interaction.response.send_message(embed=embed)
    
    @discord.app_commands.command(name="buy", description="Buy a pack with coins")
    @discord.app_commands.describe(pack_type="Type of pack to buy (standard, premium, elite, legendary)")
    async def buy_pack(self, interaction: discord.Interaction, pack_type: str = "standard"):
        """Buy a pack with coins"""
        user_id = interaction.user.id
        
        # Validate pack type
        if pack_type not in PACK_TYPES:
            pack_type = "standard"
        
        pack_config = PACK_TYPES[pack_type]
        cost = pack_config["cost"]
        
        # Check if user has enough coins
        user_data = UserManager.get_user_data(user_id)
        if user_data.get("coins", 0) < cost:
            await interaction.response.send_message(
                f"❌ You don't have enough coins! You need {cost} coins but only have {user_data.get('coins', 0)}.",
                ephemeral=True
            )
            return
        
        # Remove coins and add pack
        UserManager.remove_coins(user_id, cost)
        packs_key = f"packs_{pack_type}"
        user_data = UserManager.get_user_data(user_id)
        if packs_key not in user_data:
            user_data[packs_key] = 0
        user_data[packs_key] = user_data.get(packs_key, 0) + 1
        UserManager.save_user_data(user_id, user_data)
        
        user_data = UserManager.get_user_data(user_id)
        
        embed = discord.Embed(
            title="✅ Pack Purchased!",
            description=f"You bought a {pack_config['name']} for {cost} coins!",
            color=discord.Color.green()
        )
        embed.add_field(name="💰 Coins Remaining", value=str(user_data.get("coins", 0)), inline=True)
        embed.add_field(name="📦 Packs", value=str(user_data.get(packs_key, 0)), inline=True)
        embed.add_field(name="📊 Pack Type", value=pack_config['name'], inline=True)
        
        await interaction.response.send_message(embed=embed)
    
    @discord.app_commands.command(name="packs", description="View available pack types and prices")
    async def view_packs(self, interaction: discord.Interaction):
        """View all available pack types"""
        embed = discord.Embed(
            title="📦 Available Pack Types",
            description="Different pack types with varying rarity rates!",
            color=discord.Color.blue()
        )
        
        rarity_emojis = {
            "common": "⚪",
            "uncommon": "🟢",
            "rare": "🔵",
            "ultra_rare": "🟣",
            "secret_rare": "⭐"
        }
        
        for pack_id, pack_config in PACK_TYPES.items():
            rarity_info = "\n".join([
                f"{rarity_emojis.get(r, '⚪')}: {w*100:.1f}%"
                for r, w in pack_config["rarity_weights"].items()
            ])
            
            embed.add_field(
                name=f"{pack_config['name']} - {pack_config['cost']} coins",
                value=f"{pack_config['description']}\n\n**Rarity Rates:**\n{rarity_info}",
                inline=False
            )
        
        await interaction.response.send_message(embed=embed)

async def setup(bot):
    await bot.add_cog(PackCommands(bot))
