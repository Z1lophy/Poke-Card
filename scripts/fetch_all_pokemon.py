"""
Script to fetch ALL Pokemon from PokeAPI and generate cards
This requires: pip install pokebase requests
"""
import json
import sys
import os
import requests
from typing import Dict, List

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils.pokemon_generator import generate_pokemon_card, POKEMON_TYPES, POKEMON_RARITY_TIERS

POKEAPI_BASE = "https://pokeapi.co/api/v2"

def get_pokemon_data(pokemon_id: int) -> Dict:
    """Fetch Pokemon data from PokeAPI"""
    try:
        response = requests.get(f"{POKEAPI_BASE}/pokemon/{pokemon_id}", timeout=10)
        if response.status_code == 200:
            return response.json()
        return None
    except Exception as e:
        print(f"Error fetching Pokemon {pokemon_id}: {e}")
        return None

def get_pokemon_species_data(pokemon_id: int) -> Dict:
    """Fetch Pokemon species data for generation info"""
    try:
        response = requests.get(f"{POKEAPI_BASE}/pokemon-species/{pokemon_id}", timeout=10)
        if response.status_code == 200:
            return response.json()
        return None
    except Exception as e:
        print(f"Error fetching species {pokemon_id}: {e}")
        return None

def determine_rarity_tier(pokemon_data: Dict, species_data: Dict) -> str:
    """Determine Pokemon rarity tier based on characteristics"""
    name = pokemon_data.get("name", "").lower()
    
    # Check if legendary or mythical
    if species_data:
        is_legendary = species_data.get("is_legendary", False)
        is_mythical = species_data.get("is_mythical", False)
        
        if is_mythical:
            return "mythical"
        if is_legendary:
            return "legendary"
    
    # Check for starter Pokemon (first stage of 3-stage evolutions)
    # This is a simplified check - you'd want more sophisticated logic
    if any(starter in name for starter in ["bulbasaur", "charmander", "squirtle", 
                                           "chikorita", "cyndaquil", "totodile",
                                           "treecko", "torchic", "mudkip",
                                           "turtwig", "chimchar", "piplup",
                                           "snivy", "tepig", "oshawott",
                                           "chespin", "fennekin", "froakie",
                                           "rowlet", "litten", "popplio",
                                           "grookey", "scorbunny", "sobble",
                                           "sprigatito", "fuecoco", "quaxly"]):
        return "uncommon"
    
    # Check base stat total for rarity (higher stats = rarer)
    base_stat_total = sum(stat["base_stat"] for stat in pokemon_data.get("stats", []))
    if base_stat_total > 600:
        return "rare"
    elif base_stat_total > 500:
        return "uncommon"
    else:
        return "common"

def fetch_all_pokemon(max_id: int = 1025) -> List[Dict]:
    """Fetch all Pokemon up to max_id"""
    all_pokemon = []
    
    print(f"Fetching Pokemon data from PokeAPI (1-{max_id})...")
    print("This may take a while...")
    
    for pokemon_id in range(1, max_id + 1):
        if pokemon_id % 50 == 0:
            print(f"Progress: {pokemon_id}/{max_id}")
        
        pokemon_data = get_pokemon_data(pokemon_id)
        if not pokemon_data:
            continue
        
        species_data = get_pokemon_species_data(pokemon_id)
        
        # Extract types
        types = [t["type"]["name"].capitalize() for t in pokemon_data.get("types", [])]
        
        # Determine generation from species data
        generation = 1
        if species_data:
            gen_url = species_data.get("generation", {}).get("url", "")
            if gen_url:
                try:
                    gen_num = int(gen_url.split("/")[-2])
                    generation = gen_num
                except:
                    pass
        
        # Determine rarity tier
        rarity_tier = determine_rarity_tier(pokemon_data, species_data)
        
        pokemon_info = {
            "id": pokemon_id,
            "name": pokemon_data["name"].capitalize(),
            "types": types,
            "rarity_tier": rarity_tier,
            "generation": generation,
            "base_stats": {stat["stat"]["name"]: stat["base_stat"] 
                          for stat in pokemon_data.get("stats", [])}
        }
        
        all_pokemon.append(pokemon_info)
    
    return all_pokemon

if __name__ == "__main__":
    print("=" * 60)
    print("Pokemon Card Database Generator")
    print("Fetching ALL Pokemon from PokeAPI")
    print("=" * 60)
    
    # Fetch all Pokemon
    all_pokemon = fetch_all_pokemon(1025)  # All Pokemon up to Gen 9
    
    print(f"\nFetched {len(all_pokemon)} Pokemon!")
    
    # Generate cards
    print("\nGenerating cards...")
    all_cards = {}
    
    for pokemon in all_pokemon:
        # Determine number of variants
        variants = 1
        if pokemon["rarity_tier"] == "legendary":
            variants = 3  # Base, V, VMAX
        elif pokemon["rarity_tier"] == "mythical":
            variants = 2  # Base, Special
        elif pokemon["rarity_tier"] == "rare":
            variants = 2  # Base, V
        
        for variant in range(1, variants + 1):
            try:
                card = generate_pokemon_card(pokemon, variant)
                all_cards[card["id"]] = card
            except Exception as e:
                print(f"Error generating card for {pokemon['name']}: {e}")
    
    # Save to file
    output_file = "data/cards.json"
    os.makedirs(os.path.dirname(output_file), exist_ok=True)
    
    print(f"\nSaving {len(all_cards)} cards to {output_file}...")
    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(all_cards, f, indent=2, ensure_ascii=False)
    
    print(f"\n✅ Successfully generated {len(all_cards)} cards!")
    print(f"📁 Saved to: {output_file}")
