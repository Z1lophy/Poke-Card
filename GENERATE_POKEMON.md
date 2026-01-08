# Generating All Pokemon Cards

This guide explains how to generate cards for ALL Pokemon from all 9 generations (1000+ Pokemon).

## Quick Start (Using Existing Data)

The bot comes with Generation 1 Pokemon (151 cards) pre-loaded. To use these, just run the bot - no generation needed!

## Generate All Pokemon (1000+)

To generate cards for ALL Pokemon from all generations:

### Option 1: Using PokeAPI (Recommended)

This fetches real Pokemon data from PokeAPI and generates authentic cards:

```bash
python scripts/fetch_all_pokemon.py
```

**Requirements:**
- Internet connection
- `requests` library (already in requirements.txt)

**What it does:**
- Fetches all Pokemon data from PokeAPI (up to 1025 Pokemon)
- Determines rarity based on Pokemon characteristics (legendary, mythical, stats)
- Generates cards with proper types, abilities, and artwork URLs
- Saves to `data/cards.json`

**Time:** ~10-15 minutes (depends on API rate limits)

### Option 2: Using Pre-generated Data

If you have a Pokemon database file, you can modify `utils/pokemon_generator.py` to load it.

## Card Generation Details

### Rarity Determination

Cards are assigned rarities based on:

- **Mythical Pokemon** → Secret Rare
- **Legendary Pokemon** → Ultra Rare or Secret Rare
- **Starter Pokemon** → Uncommon or Rare
- **High Base Stats (>600)** → Rare
- **Medium Base Stats (500-600)** → Uncommon
- **Low Base Stats (<500)** → Common

### Card Variants

- **Legendary Pokemon**: Get 3 variants (Base, V, VMAX)
- **Rare Pokemon**: Get 2 variants (Base, V)
- **Common/Uncommon**: Get 1 variant (Base)

### Artwork

Card artwork URLs use PokeAPI's official artwork:
```
https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/other/official-artwork/{pokemon_id}.png
```

## Manual Database Extension

To add more Pokemon manually, edit `utils/pokemon_generator.py` and add to `POKEMON_DATABASE`:

```python
{"id": 152, "name": "Chikorita", "types": ["Grass"], "rarity_tier": "uncommon", "generation": 2},
```

Then run:
```bash
python scripts/generate_all_pokemon.py
```

## Troubleshooting

**Issue: API rate limits**
- The script includes delays between requests
- If you hit rate limits, wait a few minutes and rerun

**Issue: Missing Pokemon**
- Check that PokeAPI has the Pokemon (some newer Pokemon may not be available)
- Verify the Pokemon ID is correct

**Issue: Cards not generating**
- Check that `data/` directory exists
- Verify Python version (3.8+)
- Check error messages in console

## File Structure After Generation

```
data/
├── cards.json          # All generated cards (can be large!)
└── users/              # User data (created when bot runs)
```

The `cards.json` file will contain all Pokemon cards with:
- Pokemon ID, name, types
- HP, rarity, abilities
- Weakness, resistance, retreat cost
- Artwork URLs
- Set information

## Next Steps

After generating cards:
1. Start the bot: `python main.py`
2. Test opening packs: `/pack`
3. View your collection: `/collection`

Enjoy collecting all Pokemon! 🎴
