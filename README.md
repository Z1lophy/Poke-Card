# Poke Cards - Pokemon Card Game Bot

A Discord bot that lets you collect, open packs, and battle with Pokemon cards that have the same abilities as real Pokemon Trading Card Game cards!

**Repository**: [https://github.com/Z1lophy/Poke-Card](https://github.com/Z1lophy/Poke-Card)

## Features

- 🎴 **Collect ALL Pokemon**: Every Pokemon from all 9 generations (1000+ Pokemon!)
- 📦 **Pack Rarity System**: Multiple pack types (Standard, Premium, Elite, Legendary) with different rarity rates
- ⚔️ **Authentic Abilities**: Cards have real Pokemon TCG abilities, damage, and effects
- 🎨 **Card Art**: Beautiful Pokemon artwork for each card
- 📊 **RNG System**: Realistic rarity distribution based on actual Pokemon TCG pack rates
- 💰 **Economy System**: Earn coins, buy packs, daily rewards with streak bonuses
- 📚 **Collection Management**: View and manage your complete card collection

## Setup

### Prerequisites

- Python 3.8 or higher
- Discord Bot Token (get one from [Discord Developer Portal](https://discord.com/developers/applications))

### Installation

1. Clone this repository:
```bash
git clone https://github.com/Z1lophy/Poke-Card.git
cd Poke-Card
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Create a `.env` file in the root directory:
```
DISCORD_TOKEN=your_bot_token_here
```

4. Generate Pokemon database (optional - uses existing data by default):
```bash
# For all Pokemon (1000+), run:
python scripts/fetch_all_pokemon.py

# This will fetch from PokeAPI and generate cards for all Pokemon
```

5. Run the bot:
```bash
python main.py
```

## Commands

All commands use Discord's slash command system (`/`):

- `/pack [pack_type]` - Open a pack of cards (standard, premium, elite, legendary)
- `/buy [pack_type]` - Buy a pack with coins (prices vary by pack type)
- `/packs` - View all available pack types and their rarity rates
- `/daily` - Claim your daily reward (coins + packs with streak bonuses)
- `/collection` - View your card collection
- `/card [name]` - View details of a specific card with artwork
- `/inventory` - View your packs, coins, and stats
- `/help` - Show all available commands

### Pack Types

- **Standard Pack** (50 coins) - Normal rarity distribution
- **Premium Pack** (200 coins) - Better rare card rates
- **Elite Pack** (500 coins) - Guaranteed rare+ cards
- **Legendary Pack** (1000 coins) - Extremely high rare card rates

## Project Structure

```
poke-cards/
├── main.py                      # Bot entry point
├── bot/
│   ├── __init__.py
│   ├── bot.py                   # Bot instance
│   └── commands/                # Slash command handlers
│       ├── pack_commands.py     # Pack opening/buying
│       ├── daily_commands.py    # Daily rewards
│       ├── collection_commands.py # Collection viewing
│       └── help_commands.py     # Help command
├── data/
│   ├── cards.json               # Card database (generated)
│   └── users/                   # User data storage
├── utils/
│   ├── __init__.py
│   ├── card_manager.py          # Card operations
│   ├── pack_manager.py          # Pack system with RNG
│   ├── user_manager.py          # User data management
│   └── pokemon_generator.py     # Pokemon card generator
├── scripts/
│   ├── generate_all_pokemon.py  # Generate Pokemon database
│   └── fetch_all_pokemon.py     # Fetch from PokeAPI
└── config.py                    # Configuration
```

## Card Rarities

Cards are ranked based on real Pokemon TCG rarity:

- ⚪ **Common** (60%) - Basic Pokemon
- 🟢 **Uncommon** (30%) - Evolved Pokemon
- 🔵 **Rare** (7%) - Fully evolved, strong Pokemon
- 🟣 **Ultra Rare** (2.5%) - V, VMAX cards
- ⭐ **Secret Rare** (0.5%) - Legendary/Mythical Pokemon, special cards

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is for educational purposes. Pokemon is a trademark of Nintendo, Game Freak, and The Pokemon Company.

## Disclaimer

This bot is not affiliated with, endorsed by, or associated with Nintendo, Game Freak, or The Pokemon Company. All Pokemon-related content is used for educational purposes only.
