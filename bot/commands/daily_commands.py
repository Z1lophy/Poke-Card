"""
Daily reward commands for Poke Cards bot
"""
import discord
from discord.ext import commands
from datetime import datetime, timedelta
from utils.user_manager import UserManager
from config import DAILY_COINS, DAILY_PACKS

class DailyCommands(commands.Cog):
    """Commands for daily rewards"""
    
    def __init__(self, bot):
        self.bot = bot
    
    @discord.app_commands.command(name="daily", description="Claim your daily reward")
    async def daily_reward(self, interaction: discord.Interaction):
        """Claim daily reward"""
        user_id = interaction.user.id
        user_data = UserManager.get_user_data(user_id)
        
        # Check if user already claimed today
        last_daily = user_data.get("last_daily")
        if last_daily:
            try:
                last_claim = datetime.fromisoformat(last_daily)
                now = datetime.now()
                
                # Check if it's been less than 24 hours
                if (now - last_claim) < timedelta(hours=24):
                    next_claim = last_claim + timedelta(hours=24)
                    time_remaining = next_claim - now
                    hours = int(time_remaining.total_seconds() // 3600)
                    minutes = int((time_remaining.total_seconds() % 3600) // 60)
                    
                    await interaction.response.send_message(
                        f"⏰ You've already claimed your daily reward! Come back in {hours}h {minutes}m.",
                        ephemeral=True
                    )
                    return
                
                # Check if streak continues (claimed within 48 hours)
                if (now - last_claim) < timedelta(hours=48):
                    user_data["daily_streak"] = user_data.get("daily_streak", 0) + 1
                else:
                    user_data["daily_streak"] = 1
            except:
                user_data["daily_streak"] = 1
        else:
            user_data["daily_streak"] = 1
        
        # Give rewards
        streak = user_data["daily_streak"]
        coins_reward = DAILY_COINS + (streak * 10)  # Bonus coins for streak
        packs_reward = DAILY_PACKS
        
        # Bonus pack for 7+ day streak
        if streak >= 7:
            packs_reward += 1
        
        UserManager.add_coins(user_id, coins_reward)
        UserManager.add_pack(user_id, packs_reward)
        user_data["last_daily"] = datetime.now().isoformat()
        UserManager.save_user_data(user_id, user_data)
        
        # Create embed
        embed = discord.Embed(
            title="🎁 Daily Reward Claimed!",
            description=f"Day {streak} streak! 🔥",
            color=discord.Color.blue()
        )
        embed.add_field(name="💰 Coins", value=f"+{coins_reward}", inline=True)
        embed.add_field(name="📦 Packs", value=f"+{packs_reward}", inline=True)
        
        if streak >= 7:
            embed.add_field(name="🔥 Streak Bonus", value="+1 Extra Pack!", inline=False)
        
        await interaction.response.send_message(embed=embed)

async def setup(bot):
    await bot.add_cog(DailyCommands(bot))
