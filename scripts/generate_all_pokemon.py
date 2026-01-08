"""
Script to generate comprehensive Pokemon database
This will create cards for all Pokemon from all 9 generations
"""
import json
import sys
import os

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils.pokemon_generator import generate_pokemon_card, POKEMON_DATABASE

# Extended Pokemon database - This will be populated with all generations
# For now, we'll generate programmatically based on known Pokemon counts per generation
GENERATION_COUNTS = {
    1: 151,   # Kanto
    2: 100,   # Johto (251 total - 151 = 100 new)
    3: 135,   # Hoenn (386 total - 251 = 135 new)
    4: 107,   # Sinnoh (493 total - 386 = 107 new)
    5: 156,   # Unova (649 total - 493 = 156 new)
    6: 72,    # Kalos (721 total - 649 = 72 new)
    7: 88,    # Alola (809 total - 721 = 88 new)
    8: 96,    # Galar (905 total - 809 = 96 new)
    9: 120    # Paldea (1025 total - 905 = 120 new, approximate)
}

def generate_pokemon_data_for_generation(gen: int, start_id: int) -> list:
    """Generate Pokemon data for a specific generation"""
    pokemon_list = []
    count = GENERATION_COUNTS[gen]
    
    # This is a simplified approach - in a real implementation, you'd want
    # to use PokeAPI or a comprehensive Pokemon database
    # For now, we'll generate placeholder data that can be enhanced
    
    for i in range(count):
        pokemon_id = start_id + i
        # Placeholder name - in reality, you'd have the actual Pokemon names
        name = f"Pokemon_{pokemon_id}"
        
        # Determine rarity tier based on Pokemon characteristics
        # Starters, legendaries, and popular Pokemon are rarer
        if pokemon_id % 10 == 0:  # Every 10th Pokemon (approximation for legendaries)
            rarity_tier = "legendary"
        elif pokemon_id % 3 == 0:  # Every 3rd Pokemon
            rarity_tier = "rare"
        elif pokemon_id % 2 == 0:
            rarity_tier = "uncommon"
        else:
            rarity_tier = "common"
        
        # Placeholder types - would need actual Pokemon type data
        types = ["Normal"]  # Default type
        
        pokemon_list.append({
            "id": pokemon_id,
            "name": name,
            "types": types,
            "rarity_tier": rarity_tier,
            "generation": gen
        })
    
    return pokemon_list

def load_pokemon_from_api_format():
    """
    Load Pokemon data - In production, this would fetch from PokeAPI
    For now, we'll use the existing database and extend it
    """
    # Use existing Gen 1 data, then generate placeholders for others
    all_pokemon = POKEMON_DATABASE.copy()
    
    current_id = 152  # Start after Gen 1
    
    # Generate for generations 2-9
    for gen in range(2, 10):
        gen_pokemon = generate_pokemon_data_for_generation(gen, current_id)
        all_pokemon.extend(gen_pokemon)
        current_id += GENERATION_COUNTS[gen]
    
    return all_pokemon

if __name__ == "__main__":
    print("Generating comprehensive Pokemon database...")
    print("Note: This generates a base structure. For complete data, integrate with PokeAPI.")
    
    # For now, use the existing Gen 1 data we have
    # In production, you'd want to use PokeAPI to get all Pokemon data
    all_pokemon = POKEMON_DATABASE
    
    print(f"Loaded {len(all_pokemon)} Pokemon from database")
    print("To get all 1000+ Pokemon, integrate with PokeAPI:")
    print("  pip install pokebase")
    print("  Then fetch data from: https://pokeapi.co/")
    
    # Generate cards for all Pokemon we have
    all_cards = {}
    for pokemon in all_pokemon:
        variants = 1
        if pokemon["rarity_tier"] == "legendary":
            variants = 3  # V, VMAX variants
        elif pokemon["rarity_tier"] == "rare":
            variants = 2  # V variant
        
        for variant in range(1, variants + 1):
            try:
                card = generate_pokemon_card(pokemon, variant)
                all_cards[card["id"]] = card
            except Exception as e:
                print(f"Error generating card for {pokemon['name']}: {e}")
    
    # Save to file
    output_file = "data/cards.json"
    os.makedirs(os.path.dirname(output_file), exist_ok=True)
    
    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(all_cards, f, indent=2, ensure_ascii=False)
    
    print(f"\nGenerated {len(all_cards)} cards!")
    print(f"Saved to {output_file}")
    print("\nTo get ALL Pokemon (1000+), you'll need to:")
    print("1. Install pokebase: pip install pokebase")
    print("2. Create a script that fetches from PokeAPI")
    print("3. Map Pokemon types and characteristics to TCG format")
