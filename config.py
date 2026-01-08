"""
Configuration file for Poke Cards bot
"""
import os
from dotenv import load_dotenv

load_dotenv()

# Discord Bot Token
DISCORD_TOKEN = os.getenv("DISCORD_TOKEN")

# Bot Settings
BOT_PREFIX = "/"
BOT_NAME = "Poke Cards"

# Economy Settings
DAILY_COINS = 100
DAILY_PACKS = 1
PACK_COST = 50  # Coins to buy a pack

# Pack Settings
CARDS_PER_PACK = 5

# Real Pokemon TCG rarity weights (based on actual pack distribution)
RARITY_WEIGHTS = {
    "common": 0.60,
    "uncommon": 0.30,
    "rare": 0.07,
    "ultra_rare": 0.025,
    "secret_rare": 0.005
}

# Pack Rarities - Different pack types with different drop rates
PACK_TYPES = {
    "standard": {
        "name": "Standard Pack",
        "cost": 50,
        "rarity_weights": RARITY_WEIGHTS,
        "description": "A standard pack with normal rarity distribution"
    },
    "premium": {
        "name": "Premium Pack",
        "cost": 200,
        "rarity_weights": {
            "common": 0.40,
            "uncommon": 0.35,
            "rare": 0.15,
            "ultra_rare": 0.08,
            "secret_rare": 0.02
        },
        "description": "Premium pack with better rare card rates"
    },
    "elite": {
        "name": "Elite Pack",
        "cost": 500,
        "rarity_weights": {
            "common": 0.20,
            "uncommon": 0.30,
            "rare": 0.30,
            "ultra_rare": 0.15,
            "secret_rare": 0.05
        },
        "description": "Elite pack with guaranteed rare+ cards"
    },
    "legendary": {
        "name": "Legendary Pack",
        "cost": 1000,
        "rarity_weights": {
            "common": 0.05,
            "uncommon": 0.15,
            "rare": 0.30,
            "ultra_rare": 0.35,
            "secret_rare": 0.15
        },
        "description": "Legendary pack with extremely high rare card rates"
    }
}

# Data Paths
DATA_DIR = "data"
CARDS_FILE = f"{DATA_DIR}/cards.json"
USERS_DIR = f"{DATA_DIR}/users"
