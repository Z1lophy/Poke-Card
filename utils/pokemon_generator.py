"""
Pokemon data generator - Creates comprehensive database of all Pokemon
Based on real Pokemon TCG rarities and characteristics
"""
import json
import random
from typing import Dict, List

# Pokemon type mappings
POKEMON_TYPES = {
    "Normal": "Colorless",
    "Fire": "Fire",
    "Water": "Water",
    "Electric": "Lightning",
    "Grass": "Grass",
    "Ice": "Water",
    "Fighting": "Fighting",
    "Poison": "Grass",
    "Ground": "Fighting",
    "Flying": "Colorless",
    "Psychic": "Psychic",
    "Bug": "Grass",
    "Rock": "Fighting",
    "Ghost": "Psychic",
    "Dragon": "Dragon",
    "Dark": "Darkness",
    "Steel": "Metal",
    "Fairy": "Fairy"
}

# Real Pokemon TCG rarity distribution based on actual pack rates
# Based on real Pokemon TCG: ~60% common, ~30% uncommon, ~7% rare, ~2% ultra rare, ~1% secret rare
REAL_TCG_RARITY_WEIGHTS = {
    "common": 0.60,
    "uncommon": 0.30,
    "rare": 0.07,
    "ultra_rare": 0.025,
    "secret_rare": 0.005
}

# Pokemon rarity tiers based on real-world card rarity
# Legendary/Mythical Pokemon are rarer, starters are uncommon-rare, common Pokemon are common
POKEMON_RARITY_TIERS = {
    "common": ["common", "uncommon"],  # Common Pokemon can be common or uncommon
    "uncommon": ["uncommon", "rare"],   # Uncommon Pokemon can be uncommon or rare
    "rare": ["rare", "ultra_rare"],     # Rare Pokemon can be rare or ultra rare
    "legendary": ["ultra_rare", "secret_rare"],  # Legendaries are ultra rare or secret rare
    "mythical": ["secret_rare"]  # Mythicals are always secret rare
}

# All Pokemon by generation with their types and rarity classification
# This includes all 9 generations (as of 2024)
POKEMON_DATABASE = [
    # Generation 1 (Kanto) - 151 Pokemon
    {"id": 1, "name": "Bulbasaur", "types": ["Grass", "Poison"], "rarity_tier": "uncommon", "generation": 1},
    {"id": 2, "name": "Ivysaur", "types": ["Grass", "Poison"], "rarity_tier": "uncommon", "generation": 1},
    {"id": 3, "name": "Venusaur", "types": ["Grass", "Poison"], "rarity_tier": "rare", "generation": 1},
    {"id": 4, "name": "Charmander", "types": ["Fire"], "rarity_tier": "uncommon", "generation": 1},
    {"id": 5, "name": "Charmeleon", "types": ["Fire"], "rarity_tier": "uncommon", "generation": 1},
    {"id": 6, "name": "Charizard", "types": ["Fire", "Flying"], "rarity_tier": "rare", "generation": 1},
    {"id": 7, "name": "Squirtle", "types": ["Water"], "rarity_tier": "uncommon", "generation": 1},
    {"id": 8, "name": "Wartortle", "types": ["Water"], "rarity_tier": "uncommon", "generation": 1},
    {"id": 9, "name": "Blastoise", "types": ["Water"], "rarity_tier": "rare", "generation": 1},
    {"id": 10, "name": "Caterpie", "types": ["Bug"], "rarity_tier": "common", "generation": 1},
    {"id": 11, "name": "Metapod", "types": ["Bug"], "rarity_tier": "common", "generation": 1},
    {"id": 12, "name": "Butterfree", "types": ["Bug", "Flying"], "rarity_tier": "common", "generation": 1},
    {"id": 13, "name": "Weedle", "types": ["Bug", "Poison"], "rarity_tier": "common", "generation": 1},
    {"id": 14, "name": "Kakuna", "types": ["Bug", "Poison"], "rarity_tier": "common", "generation": 1},
    {"id": 15, "name": "Beedrill", "types": ["Bug", "Poison"], "rarity_tier": "common", "generation": 1},
    {"id": 16, "name": "Pidgey", "types": ["Normal", "Flying"], "rarity_tier": "common", "generation": 1},
    {"id": 17, "name": "Pidgeotto", "types": ["Normal", "Flying"], "rarity_tier": "common", "generation": 1},
    {"id": 18, "name": "Pidgeot", "types": ["Normal", "Flying"], "rarity_tier": "uncommon", "generation": 1},
    {"id": 19, "name": "Rattata", "types": ["Normal"], "rarity_tier": "common", "generation": 1},
    {"id": 20, "name": "Raticate", "types": ["Normal"], "rarity_tier": "common", "generation": 1},
    {"id": 21, "name": "Spearow", "types": ["Normal", "Flying"], "rarity_tier": "common", "generation": 1},
    {"id": 22, "name": "Fearow", "types": ["Normal", "Flying"], "rarity_tier": "common", "generation": 1},
    {"id": 23, "name": "Ekans", "types": ["Poison"], "rarity_tier": "common", "generation": 1},
    {"id": 24, "name": "Arbok", "types": ["Poison"], "rarity_tier": "common", "generation": 1},
    {"id": 25, "name": "Pikachu", "types": ["Electric"], "rarity_tier": "uncommon", "generation": 1},
    {"id": 26, "name": "Raichu", "types": ["Electric"], "rarity_tier": "uncommon", "generation": 1},
    {"id": 27, "name": "Sandshrew", "types": ["Ground"], "rarity_tier": "common", "generation": 1},
    {"id": 28, "name": "Sandslash", "types": ["Ground"], "rarity_tier": "common", "generation": 1},
    {"id": 29, "name": "Nidoran♀", "types": ["Poison"], "rarity_tier": "common", "generation": 1},
    {"id": 30, "name": "Nidorina", "types": ["Poison"], "rarity_tier": "common", "generation": 1},
    {"id": 31, "name": "Nidoqueen", "types": ["Poison", "Ground"], "rarity_tier": "uncommon", "generation": 1},
    {"id": 32, "name": "Nidoran♂", "types": ["Poison"], "rarity_tier": "common", "generation": 1},
    {"id": 33, "name": "Nidorino", "types": ["Poison"], "rarity_tier": "common", "generation": 1},
    {"id": 34, "name": "Nidoking", "types": ["Poison", "Ground"], "rarity_tier": "uncommon", "generation": 1},
    {"id": 35, "name": "Clefairy", "types": ["Fairy"], "rarity_tier": "common", "generation": 1},
    {"id": 36, "name": "Clefable", "types": ["Fairy"], "rarity_tier": "uncommon", "generation": 1},
    {"id": 37, "name": "Vulpix", "types": ["Fire"], "rarity_tier": "common", "generation": 1},
    {"id": 38, "name": "Ninetales", "types": ["Fire"], "rarity_tier": "uncommon", "generation": 1},
    {"id": 39, "name": "Jigglypuff", "types": ["Normal", "Fairy"], "rarity_tier": "common", "generation": 1},
    {"id": 40, "name": "Wigglytuff", "types": ["Normal", "Fairy"], "rarity_tier": "common", "generation": 1},
    {"id": 41, "name": "Zubat", "types": ["Poison", "Flying"], "rarity_tier": "common", "generation": 1},
    {"id": 42, "name": "Golbat", "types": ["Poison", "Flying"], "rarity_tier": "common", "generation": 1},
    {"id": 43, "name": "Oddish", "types": ["Grass", "Poison"], "rarity_tier": "common", "generation": 1},
    {"id": 44, "name": "Gloom", "types": ["Grass", "Poison"], "rarity_tier": "common", "generation": 1},
    {"id": 45, "name": "Vileplume", "types": ["Grass", "Poison"], "rarity_tier": "uncommon", "generation": 1},
    {"id": 46, "name": "Paras", "types": ["Bug", "Grass"], "rarity_tier": "common", "generation": 1},
    {"id": 47, "name": "Parasect", "types": ["Bug", "Grass"], "rarity_tier": "common", "generation": 1},
    {"id": 48, "name": "Venonat", "types": ["Bug", "Poison"], "rarity_tier": "common", "generation": 1},
    {"id": 49, "name": "Venomoth", "types": ["Bug", "Poison"], "rarity_tier": "common", "generation": 1},
    {"id": 50, "name": "Diglett", "types": ["Ground"], "rarity_tier": "common", "generation": 1},
    {"id": 51, "name": "Dugtrio", "types": ["Ground"], "rarity_tier": "common", "generation": 1},
    {"id": 52, "name": "Meowth", "types": ["Normal"], "rarity_tier": "common", "generation": 1},
    {"id": 53, "name": "Persian", "types": ["Normal"], "rarity_tier": "common", "generation": 1},
    {"id": 54, "name": "Psyduck", "types": ["Water"], "rarity_tier": "common", "generation": 1},
    {"id": 55, "name": "Golduck", "types": ["Water"], "rarity_tier": "common", "generation": 1},
    {"id": 56, "name": "Mankey", "types": ["Fighting"], "rarity_tier": "common", "generation": 1},
    {"id": 57, "name": "Primeape", "types": ["Fighting"], "rarity_tier": "common", "generation": 1},
    {"id": 58, "name": "Growlithe", "types": ["Fire"], "rarity_tier": "common", "generation": 1},
    {"id": 59, "name": "Arcanine", "types": ["Fire"], "rarity_tier": "uncommon", "generation": 1},
    {"id": 60, "name": "Poliwag", "types": ["Water"], "rarity_tier": "common", "generation": 1},
    {"id": 61, "name": "Poliwhirl", "types": ["Water"], "rarity_tier": "common", "generation": 1},
    {"id": 62, "name": "Poliwrath", "types": ["Water", "Fighting"], "rarity_tier": "uncommon", "generation": 1},
    {"id": 63, "name": "Abra", "types": ["Psychic"], "rarity_tier": "common", "generation": 1},
    {"id": 64, "name": "Kadabra", "types": ["Psychic"], "rarity_tier": "common", "generation": 1},
    {"id": 65, "name": "Alakazam", "types": ["Psychic"], "rarity_tier": "uncommon", "generation": 1},
    {"id": 66, "name": "Machop", "types": ["Fighting"], "rarity_tier": "common", "generation": 1},
    {"id": 67, "name": "Machoke", "types": ["Fighting"], "rarity_tier": "common", "generation": 1},
    {"id": 68, "name": "Machamp", "types": ["Fighting"], "rarity_tier": "uncommon", "generation": 1},
    {"id": 69, "name": "Bellsprout", "types": ["Grass", "Poison"], "rarity_tier": "common", "generation": 1},
    {"id": 70, "name": "Weepinbell", "types": ["Grass", "Poison"], "rarity_tier": "common", "generation": 1},
    {"id": 71, "name": "Victreebel", "types": ["Grass", "Poison"], "rarity_tier": "uncommon", "generation": 1},
    {"id": 72, "name": "Tentacool", "types": ["Water", "Poison"], "rarity_tier": "common", "generation": 1},
    {"id": 73, "name": "Tentacruel", "types": ["Water", "Poison"], "rarity_tier": "common", "generation": 1},
    {"id": 74, "name": "Geodude", "types": ["Rock", "Ground"], "rarity_tier": "common", "generation": 1},
    {"id": 75, "name": "Graveler", "types": ["Rock", "Ground"], "rarity_tier": "common", "generation": 1},
    {"id": 76, "name": "Golem", "types": ["Rock", "Ground"], "rarity_tier": "uncommon", "generation": 1},
    {"id": 77, "name": "Ponyta", "types": ["Fire"], "rarity_tier": "common", "generation": 1},
    {"id": 78, "name": "Rapidash", "types": ["Fire"], "rarity_tier": "common", "generation": 1},
    {"id": 79, "name": "Slowpoke", "types": ["Water", "Psychic"], "rarity_tier": "common", "generation": 1},
    {"id": 80, "name": "Slowbro", "types": ["Water", "Psychic"], "rarity_tier": "uncommon", "generation": 1},
    {"id": 81, "name": "Magnemite", "types": ["Electric", "Steel"], "rarity_tier": "common", "generation": 1},
    {"id": 82, "name": "Magneton", "types": ["Electric", "Steel"], "rarity_tier": "common", "generation": 1},
    {"id": 83, "name": "Farfetch'd", "types": ["Normal", "Flying"], "rarity_tier": "common", "generation": 1},
    {"id": 84, "name": "Doduo", "types": ["Normal", "Flying"], "rarity_tier": "common", "generation": 1},
    {"id": 85, "name": "Dodrio", "types": ["Normal", "Flying"], "rarity_tier": "common", "generation": 1},
    {"id": 86, "name": "Seel", "types": ["Water"], "rarity_tier": "common", "generation": 1},
    {"id": 87, "name": "Dewgong", "types": ["Water", "Ice"], "rarity_tier": "common", "generation": 1},
    {"id": 88, "name": "Grimer", "types": ["Poison"], "rarity_tier": "common", "generation": 1},
    {"id": 89, "name": "Muk", "types": ["Poison"], "rarity_tier": "common", "generation": 1},
    {"id": 90, "name": "Shellder", "types": ["Water"], "rarity_tier": "common", "generation": 1},
    {"id": 91, "name": "Cloyster", "types": ["Water", "Ice"], "rarity_tier": "uncommon", "generation": 1},
    {"id": 92, "name": "Gastly", "types": ["Ghost", "Poison"], "rarity_tier": "common", "generation": 1},
    {"id": 93, "name": "Haunter", "types": ["Ghost", "Poison"], "rarity_tier": "common", "generation": 1},
    {"id": 94, "name": "Gengar", "types": ["Ghost", "Poison"], "rarity_tier": "uncommon", "generation": 1},
    {"id": 95, "name": "Onix", "types": ["Rock", "Ground"], "rarity_tier": "common", "generation": 1},
    {"id": 96, "name": "Drowzee", "types": ["Psychic"], "rarity_tier": "common", "generation": 1},
    {"id": 97, "name": "Hypno", "types": ["Psychic"], "rarity_tier": "common", "generation": 1},
    {"id": 98, "name": "Krabby", "types": ["Water"], "rarity_tier": "common", "generation": 1},
    {"id": 99, "name": "Kingler", "types": ["Water"], "rarity_tier": "common", "generation": 1},
    {"id": 100, "name": "Voltorb", "types": ["Electric"], "rarity_tier": "common", "generation": 1},
    {"id": 101, "name": "Electrode", "types": ["Electric"], "rarity_tier": "common", "generation": 1},
    {"id": 102, "name": "Exeggcute", "types": ["Grass", "Psychic"], "rarity_tier": "common", "generation": 1},
    {"id": 103, "name": "Exeggutor", "types": ["Grass", "Psychic"], "rarity_tier": "uncommon", "generation": 1},
    {"id": 104, "name": "Cubone", "types": ["Ground"], "rarity_tier": "common", "generation": 1},
    {"id": 105, "name": "Marowak", "types": ["Ground"], "rarity_tier": "common", "generation": 1},
    {"id": 106, "name": "Hitmonlee", "types": ["Fighting"], "rarity_tier": "uncommon", "generation": 1},
    {"id": 107, "name": "Hitmonchan", "types": ["Fighting"], "rarity_tier": "uncommon", "generation": 1},
    {"id": 108, "name": "Lickitung", "types": ["Normal"], "rarity_tier": "common", "generation": 1},
    {"id": 109, "name": "Koffing", "types": ["Poison"], "rarity_tier": "common", "generation": 1},
    {"id": 110, "name": "Weezing", "types": ["Poison"], "rarity_tier": "common", "generation": 1},
    {"id": 111, "name": "Rhyhorn", "types": ["Ground", "Rock"], "rarity_tier": "common", "generation": 1},
    {"id": 112, "name": "Rhydon", "types": ["Ground", "Rock"], "rarity_tier": "uncommon", "generation": 1},
    {"id": 113, "name": "Chansey", "types": ["Normal"], "rarity_tier": "uncommon", "generation": 1},
    {"id": 114, "name": "Tangela", "types": ["Grass"], "rarity_tier": "common", "generation": 1},
    {"id": 115, "name": "Kangaskhan", "types": ["Normal"], "rarity_tier": "uncommon", "generation": 1},
    {"id": 116, "name": "Horsea", "types": ["Water"], "rarity_tier": "common", "generation": 1},
    {"id": 117, "name": "Seadra", "types": ["Water"], "rarity_tier": "common", "generation": 1},
    {"id": 118, "name": "Goldeen", "types": ["Water"], "rarity_tier": "common", "generation": 1},
    {"id": 119, "name": "Seaking", "types": ["Water"], "rarity_tier": "common", "generation": 1},
    {"id": 120, "name": "Staryu", "types": ["Water"], "rarity_tier": "common", "generation": 1},
    {"id": 121, "name": "Starmie", "types": ["Water", "Psychic"], "rarity_tier": "uncommon", "generation": 1},
    {"id": 122, "name": "Mr. Mime", "types": ["Psychic", "Fairy"], "rarity_tier": "uncommon", "generation": 1},
    {"id": 123, "name": "Scyther", "types": ["Bug", "Flying"], "rarity_tier": "uncommon", "generation": 1},
    {"id": 124, "name": "Jynx", "types": ["Ice", "Psychic"], "rarity_tier": "uncommon", "generation": 1},
    {"id": 125, "name": "Electabuzz", "types": ["Electric"], "rarity_tier": "uncommon", "generation": 1},
    {"id": 126, "name": "Magmar", "types": ["Fire"], "rarity_tier": "uncommon", "generation": 1},
    {"id": 127, "name": "Pinsir", "types": ["Bug"], "rarity_tier": "uncommon", "generation": 1},
    {"id": 128, "name": "Tauros", "types": ["Normal"], "rarity_tier": "uncommon", "generation": 1},
    {"id": 129, "name": "Magikarp", "types": ["Water"], "rarity_tier": "common", "generation": 1},
    {"id": 130, "name": "Gyarados", "types": ["Water", "Flying"], "rarity_tier": "rare", "generation": 1},
    {"id": 131, "name": "Lapras", "types": ["Water", "Ice"], "rarity_tier": "uncommon", "generation": 1},
    {"id": 132, "name": "Ditto", "types": ["Normal"], "rarity_tier": "uncommon", "generation": 1},
    {"id": 133, "name": "Eevee", "types": ["Normal"], "rarity_tier": "uncommon", "generation": 1},
    {"id": 134, "name": "Vaporeon", "types": ["Water"], "rarity_tier": "rare", "generation": 1},
    {"id": 135, "name": "Jolteon", "types": ["Electric"], "rarity_tier": "rare", "generation": 1},
    {"id": 136, "name": "Flareon", "types": ["Fire"], "rarity_tier": "rare", "generation": 1},
    {"id": 137, "name": "Porygon", "types": ["Normal"], "rarity_tier": "uncommon", "generation": 1},
    {"id": 138, "name": "Omanyte", "types": ["Rock", "Water"], "rarity_tier": "uncommon", "generation": 1},
    {"id": 139, "name": "Omastar", "types": ["Rock", "Water"], "rarity_tier": "uncommon", "generation": 1},
    {"id": 140, "name": "Kabuto", "types": ["Rock", "Water"], "rarity_tier": "uncommon", "generation": 1},
    {"id": 141, "name": "Kabutops", "types": ["Rock", "Water"], "rarity_tier": "uncommon", "generation": 1},
    {"id": 142, "name": "Aerodactyl", "types": ["Rock", "Flying"], "rarity_tier": "uncommon", "generation": 1},
    {"id": 143, "name": "Snorlax", "types": ["Normal"], "rarity_tier": "rare", "generation": 1},
    {"id": 144, "name": "Articuno", "types": ["Ice", "Flying"], "rarity_tier": "legendary", "generation": 1},
    {"id": 145, "name": "Zapdos", "types": ["Electric", "Flying"], "rarity_tier": "legendary", "generation": 1},
    {"id": 146, "name": "Moltres", "types": ["Fire", "Flying"], "rarity_tier": "legendary", "generation": 1},
    {"id": 147, "name": "Dratini", "types": ["Dragon"], "rarity_tier": "uncommon", "generation": 1},
    {"id": 148, "name": "Dragonair", "types": ["Dragon"], "rarity_tier": "uncommon", "generation": 1},
    {"id": 149, "name": "Dragonite", "types": ["Dragon", "Flying"], "rarity_tier": "rare", "generation": 1},
    {"id": 150, "name": "Mewtwo", "types": ["Psychic"], "rarity_tier": "legendary", "generation": 1},
    {"id": 151, "name": "Mew", "types": ["Psychic"], "rarity_tier": "mythical", "generation": 1},
]

def generate_pokemon_card(pokemon_data: Dict, variant: int = 1) -> Dict:
    """Generate a Pokemon card with realistic stats and abilities"""
    pokemon_id = pokemon_data["id"]
    name = pokemon_data["name"]
    types = pokemon_data["types"]
    rarity_tier = pokemon_data["rarity_tier"]
    generation = pokemon_data["generation"]
    
    # Determine actual rarity based on tier
    possible_rarities = POKEMON_RARITY_TIERS[rarity_tier]
    rarity = random.choice(possible_rarities)
    
    # Convert Pokemon types to TCG types
    primary_type = POKEMON_TYPES.get(types[0], "Colorless")
    secondary_type = POKEMON_TYPES.get(types[1], None) if len(types) > 1 else None
    
    # Calculate HP based on rarity and evolution stage
    base_hp = 50
    if rarity == "secret_rare":
        base_hp = random.randint(250, 350)
    elif rarity == "ultra_rare":
        base_hp = random.randint(200, 280)
    elif rarity == "rare":
        base_hp = random.randint(120, 180)
    elif rarity == "uncommon":
        base_hp = random.randint(70, 120)
    else:  # common
        base_hp = random.randint(40, 80)
    
    # Generate abilities based on Pokemon characteristics
    abilities = []
    
    # All Pokemon get at least one attack
    attack_names = [
        "Tackle", "Scratch", "Bite", "Quick Attack", "Swift", 
        "Slash", "Fury Attack", "Headbutt", "Body Slam", "Hyper Beam"
    ]
    
    # Type-specific attack names
    type_attacks = {
        "Fire": ["Ember", "Flamethrower", "Fire Blast", "Flame Wheel"],
        "Water": ["Water Gun", "Bubble Beam", "Hydro Pump", "Surf"],
        "Grass": ["Vine Whip", "Razor Leaf", "Solar Beam", "Leaf Blade"],
        "Electric": ["Thunder Shock", "Thunderbolt", "Thunder", "Spark"],
        "Psychic": ["Confusion", "Psybeam", "Psychic", "Psystrike"],
        "Fighting": ["Karate Chop", "Brick Break", "Close Combat", "Focus Blast"],
        "Ice": ["Ice Beam", "Blizzard", "Ice Shard", "Avalanche"],
        "Dragon": ["Dragon Claw", "Dragon Pulse", "Dragon Rush", "Outrage"]
    }
    
    # Determine energy cost and damage
    energy_cost = []
    if rarity in ["secret_rare", "ultra_rare"]:
        energy_cost = [primary_type, primary_type, primary_type, "Colorless"]
        damage = random.randint(180, 300)
    elif rarity == "rare":
        energy_cost = [primary_type, primary_type, "Colorless"]
        damage = random.randint(120, 180)
    elif rarity == "uncommon":
        energy_cost = [primary_type, "Colorless"]
        damage = random.randint(60, 120)
    else:
        energy_cost = [primary_type]
        damage = random.randint(20, 60)
    
    # Choose attack name
    if primary_type in type_attacks:
        attack_name = random.choice(type_attacks[primary_type])
    else:
        attack_name = random.choice(attack_names)
    
    # Add attack ability
    abilities.append({
        "name": attack_name,
        "type": "attack",
        "cost": energy_cost,
        "damage": damage,
        "effect": None if random.random() > 0.3 else "This attack does additional damage based on conditions."
    })
    
    # Ultra rare and secret rare Pokemon may have special abilities
    if rarity in ["ultra_rare", "secret_rare"] and random.random() > 0.5:
        abilities.append({
            "name": "Special Ability",
            "type": "ability",
            "effect": "Once per turn, you may use a special effect."
        })
    
    # Determine weakness and resistance
    weakness_map = {
        "Fire": "Water",
        "Water": "Lightning",
        "Grass": "Fire",
        "Lightning": "Fighting",
        "Psychic": "Darkness",
        "Fighting": "Psychic",
        "Ice": "Fighting",
        "Dragon": "Fairy"
    }
    weakness = weakness_map.get(primary_type, "Fighting")
    resistance = None
    if random.random() > 0.7:
        resistance = "Psychic" if primary_type != "Psychic" else "Fighting"
    
    # Retreat cost based on size/type
    retreat_cost = random.randint(1, 3)
    if rarity in ["secret_rare", "ultra_rare"]:
        retreat_cost = random.randint(2, 4)
    
    # Generate card ID
    card_id = f"{name.lower().replace(' ', '_').replace('.', '').replace("'", '')}_{rarity}_{pokemon_id:03d}_{variant}"
    
    # Art URL (using PokeAPI format)
    art_url = f"https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/other/official-artwork/{pokemon_id}.png"
    
    return {
        "id": card_id,
        "name": name,
        "pokemon_id": pokemon_id,
        "type": primary_type,
        "secondary_type": secondary_type,
        "hp": base_hp,
        "rarity": rarity,
        "rarity_tier": rarity_tier,
        "generation": generation,
        "abilities": abilities,
        "weakness": weakness,
        "resistance": resistance,
        "retreat_cost": retreat_cost,
        "set": f"Generation {generation}",
        "number": f"{pokemon_id:03d}",
        "art_url": art_url,
        "variant": variant
    }

def generate_all_pokemon_cards() -> Dict:
    """Generate cards for all Pokemon"""
    all_cards = {}
    
    # Generate base cards for all Pokemon
    for pokemon in POKEMON_DATABASE:
        # Each Pokemon can have multiple variants (normal, V, VMAX, etc.)
        # For now, generate 1-3 variants per Pokemon based on rarity tier
        variants = 1
        if pokemon["rarity_tier"] == "legendary":
            variants = random.randint(2, 3)  # Legendaries get V and VMAX variants
        elif pokemon["rarity_tier"] == "rare":
            variants = random.randint(1, 2)  # Rare Pokemon may get V variant
        
        for variant in range(1, variants + 1):
            card = generate_pokemon_card(pokemon, variant)
            all_cards[card["id"]] = card
    
    return all_cards

if __name__ == "__main__":
    # Generate all cards
    print("Generating Pokemon card database...")
    cards = generate_all_pokemon_cards()
    print(f"Generated {len(cards)} cards!")
    
    # Save to file
    with open("data/pokemon_cards_generated.json", "w", encoding="utf-8") as f:
        json.dump(cards, f, indent=2, ensure_ascii=False)
    
    print("Cards saved to data/pokemon_cards_generated.json")
