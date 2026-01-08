"""
Collection and card viewing commands for Poke Cards bot
"""
import discord
from discord.ext import commands
from utils.user_manager import UserManager
from utils.card_manager import CardManager
from utils.pack_manager import PackManager

class CollectionCommands(commands.Cog):
    """Commands for viewing collection and cards"""
    
    def __init__(self, bot):
        self.bot = bot
    
    @discord.app_commands.command(name="collection", description="View your card collection")
    async def view_collection(self, interaction: discord.Interaction):
        """View user's card collection"""
        user_id = interaction.user.id
        collection = UserManager.get_user_collection(user_id)
        
        if not collection:
            await interaction.response.send_message(
                "📭 Your collection is empty! Open some packs with `/pack` to get started!",
                ephemeral=True
            )
            return
        
        # Get card details
        cards_data = []
        total_cards = 0
        for card_id, quantity in collection.items():
            card = CardManager.get_card(card_id)
            if card:
                cards_data.append({
                    "name": card.get("name", "Unknown"),
                    "quantity": quantity,
                    "rarity": card.get("rarity", "common"),
                    "type": card.get("type", "Unknown")
                })
                total_cards += quantity
        
        # Sort by rarity and name
        rarity_order = {"secret_rare": 0, "ultra_rare": 1, "rare": 2, "uncommon": 3, "common": 4}
        cards_data.sort(key=lambda x: (rarity_order.get(x["rarity"], 5), x["name"]))
        
        # Create embed
        embed = discord.Embed(
            title=f"📚 {interaction.user.display_name}'s Collection",
            description=f"Total Cards: {total_cards} | Unique Cards: {len(cards_data)}",
            color=discord.Color.purple()
        )
        
        # Add cards (limit to 25 fields for Discord)
        display_cards = cards_data[:25]
        for card_info in display_cards:
            rarity_emoji = PackManager._get_rarity_emoji(card_info["rarity"])
            type_emoji = PackManager._get_type_emoji(card_info["type"])
            embed.add_field(
                name=f"{rarity_emoji} {card_info['name']} {type_emoji}",
                value=f"x{card_info['quantity']}",
                inline=True
            )
        
        if len(cards_data) > 25:
            embed.set_footer(text=f"Showing 25 of {len(cards_data)} unique cards")
        
        await interaction.response.send_message(embed=embed)
    
    @discord.app_commands.command(name="card", description="View details of a specific card")
    async def view_card(self, interaction: discord.Interaction, name: str):
        """View details of a specific card"""
        # Search for card
        results = CardManager.search_cards(name)
        
        if not results:
            await interaction.response.send_message(
                f"❌ No card found matching '{name}'. Try searching with `/collection` to see your cards.",
                ephemeral=True
            )
            return
        
        # If multiple results, show first one
        card = results[0]
        card_display = PackManager.format_card_display(card)
        
        # Check if user owns this card
        user_id = interaction.user.id
        collection = UserManager.get_user_collection(user_id)
        owned = collection.get(card["id"], 0)
        
        embed = discord.Embed(
            title=f"🃏 {card.get('name')}",
            description=card_display,
            color=discord.Color.blue()
        )
        
        # Add card art if available
        art_url = PackManager.get_card_art_url(card)
        if art_url:
            embed.set_image(url=art_url)
        
        embed.add_field(name="📦 Owned", value=f"x{owned}", inline=True)
        embed.add_field(name="📊 Set", value=card.get("set", "Unknown"), inline=True)
        embed.add_field(name="🔢 Number", value=card.get("number", "N/A"), inline=True)
        
        if len(results) > 1:
            embed.set_footer(text=f"Showing first result. {len(results)} total matches found.")
        
        await interaction.response.send_message(embed=embed)
    
    @discord.app_commands.command(name="inventory", description="View your packs and coins")
    async def view_inventory(self, interaction: discord.Interaction):
        """View user's inventory"""
        user_id = interaction.user.id
        user_data = UserManager.get_user_data(user_id)
        
        collection = UserManager.get_user_collection(user_id)
        total_cards = sum(collection.values())
        unique_cards = len(collection)
        
        embed = discord.Embed(
            title=f"💼 {interaction.user.display_name}'s Inventory",
            color=discord.Color.gold()
        )
        embed.add_field(name="💰 Coins", value=str(user_data.get("coins", 0)), inline=True)
        embed.add_field(name="📦 Packs", value=str(user_data.get("packs", 0)), inline=True)
        embed.add_field(name="🃏 Total Cards", value=str(total_cards), inline=True)
        embed.add_field(name="📚 Unique Cards", value=str(unique_cards), inline=True)
        embed.add_field(name="🔥 Daily Streak", value=str(user_data.get("daily_streak", 0)), inline=True)
        embed.add_field(name="📊 Cards Opened", value=str(user_data.get("total_cards_opened", 0)), inline=True)
        
        await interaction.response.send_message(embed=embed)

async def setup(bot):
    await bot.add_cog(CollectionCommands(bot))
