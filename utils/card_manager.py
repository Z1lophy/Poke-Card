"""
Card database and management for Poke Cards bot
"""
import json
import os
from typing import Dict, List, Optional
from config import CARDS_FILE

class CardManager:
    """Manages card database and operations"""
    
    _cards_cache: Optional[Dict] = None
    
    @staticmethod
    def load_cards() -> Dict:
        """Load cards from database"""
        if CardManager._cards_cache is not None:
            return CardManager._cards_cache
        
        if os.path.exists(CARDS_FILE):
            with open(CARDS_FILE, 'r', encoding='utf-8') as f:
                CardManager._cards_cache = json.load(f)
        else:
            # Initialize with default cards if file doesn't exist
            CardManager._cards_cache = CardManager._get_default_cards()
            CardManager.save_cards()
        
        return CardManager._cards_cache
    
    @staticmethod
    def save_cards():
        """Save cards to database"""
        os.makedirs(os.path.dirname(CARDS_FILE), exist_ok=True)
        with open(CARDS_FILE, 'w', encoding='utf-8') as f:
            json.dump(CardManager._cards_cache, f, indent=2, ensure_ascii=False)
    
    @staticmethod
    def get_card(card_id: str) -> Optional[Dict]:
        """Get a specific card by ID"""
        cards = CardManager.load_cards()
        return cards.get(card_id)
    
    @staticmethod
    def get_all_cards() -> Dict:
        """Get all cards"""
        return CardManager.load_cards()
    
    @staticmethod
    def search_cards(query: str) -> List[Dict]:
        """Search for cards by name"""
        cards = CardManager.load_cards()
        query_lower = query.lower()
        results = []
        
        for card_id, card in cards.items():
            if query_lower in card.get("name", "").lower():
                results.append({**card, "id": card_id})
        
        return results
    
    @staticmethod
    def _get_default_cards() -> Dict:
        """Get default card database with real Pokemon card abilities"""
        return {
            "pikachu_vmax_001": {
                "name": "Pikachu VMAX",
                "type": "Lightning",
                "hp": 310,
                "rarity": "ultra_rare",
                "abilities": [
                    {
                        "name": "G-Max Volt Tackle",
                        "type": "attack",
                        "cost": ["Lightning", "Lightning", "Colorless"],
                        "damage": 200,
                        "effect": "This attack does 30 damage to each of your opponent's Benched Pokemon. (Don't apply Weakness and Resistance for Benched Pokemon.)"
                    }
                ],
                "weakness": "Fighting",
                "resistance": "Metal",
                "retreat_cost": 2,
                "set": "Sword & Shield",
                "number": "001"
            },
            "charizard_v_002": {
                "name": "Charizard V",
                "type": "Fire",
                "hp": 220,
                "rarity": "ultra_rare",
                "abilities": [
                    {
                        "name": "Claw Slash",
                        "type": "attack",
                        "cost": ["Fire", "Fire", "Colorless"],
                        "damage": 180,
                        "effect": None
                    }
                ],
                "weakness": "Water",
                "resistance": None,
                "retreat_cost": 2,
                "set": "Sword & Shield",
                "number": "002"
            },
            "venusaur_v_003": {
                "name": "Venusaur V",
                "type": "Grass",
                "hp": 220,
                "rarity": "ultra_rare",
                "abilities": [
                    {
                        "name": "Solar Beam",
                        "type": "attack",
                        "cost": ["Grass", "Grass", "Colorless"],
                        "damage": 160,
                        "effect": None
                    }
                ],
                "weakness": "Fire",
                "resistance": None,
                "retreat_cost": 3,
                "set": "Sword & Shield",
                "number": "003"
            },
            "blastoise_v_004": {
                "name": "Blastoise V",
                "type": "Water",
                "hp": 220,
                "rarity": "ultra_rare",
                "abilities": [
                    {
                        "name": "Hydro Pump",
                        "type": "attack",
                        "cost": ["Water", "Water", "Colorless"],
                        "damage": 160,
                        "effect": "This attack does 20 more damage for each Water Energy attached to this Pokemon."
                    }
                ],
                "weakness": "Lightning",
                "resistance": None,
                "retreat_cost": 2,
                "set": "Sword & Shield",
                "number": "004"
            },
            "mewtwo_v_005": {
                "name": "Mewtwo V",
                "type": "Psychic",
                "hp": 220,
                "rarity": "ultra_rare",
                "abilities": [
                    {
                        "name": "Psystrike",
                        "type": "attack",
                        "cost": ["Psychic", "Psychic", "Colorless"],
                        "damage": 180,
                        "effect": None
                    }
                ],
                "weakness": "Darkness",
                "resistance": "Fighting",
                "retreat_cost": 2,
                "set": "Sword & Shield",
                "number": "005"
            },
            "pikachu_common_006": {
                "name": "Pikachu",
                "type": "Lightning",
                "hp": 60,
                "rarity": "common",
                "abilities": [
                    {
                        "name": "Thunder Shock",
                        "type": "attack",
                        "cost": ["Lightning"],
                        "damage": 20,
                        "effect": "Flip a coin. If tails, this Pokemon does 10 damage to itself."
                    }
                ],
                "weakness": "Fighting",
                "resistance": "Metal",
                "retreat_cost": 1,
                "set": "Base Set",
                "number": "006"
            },
            "charizard_rare_007": {
                "name": "Charizard",
                "type": "Fire",
                "hp": 120,
                "rarity": "rare",
                "abilities": [
                    {
                        "name": "Fire Spin",
                        "type": "attack",
                        "cost": ["Fire", "Fire", "Fire", "Colorless"],
                        "damage": 100,
                        "effect": "Discard 2 Energy from this Pokemon."
                    }
                ],
                "weakness": "Water",
                "resistance": None,
                "retreat_cost": 3,
                "set": "Base Set",
                "number": "007"
            },
            "snorlax_vmax_008": {
                "name": "Snorlax VMAX",
                "type": "Colorless",
                "hp": 340,
                "rarity": "ultra_rare",
                "abilities": [
                    {
                        "name": "G-Max Replenish",
                        "type": "ability",
                        "effect": "Once during your turn, you may put a card from your discard pile into your hand."
                    },
                    {
                        "name": "Max Impact",
                        "type": "attack",
                        "cost": ["Colorless", "Colorless", "Colorless", "Colorless"],
                        "damage": 180,
                        "effect": None
                    }
                ],
                "weakness": "Fighting",
                "resistance": None,
                "retreat_cost": 3,
                "set": "Sword & Shield",
                "number": "008"
            },
            "lucario_v_009": {
                "name": "Lucario V",
                "type": "Fighting",
                "hp": 210,
                "rarity": "rare",
                "abilities": [
                    {
                        "name": "Aura Sphere",
                        "type": "attack",
                        "cost": ["Fighting", "Fighting"],
                        "damage": 120,
                        "effect": "This attack's damage isn't affected by any effects on your opponent's Active Pokemon."
                    }
                ],
                "weakness": "Psychic",
                "resistance": None,
                "retreat_cost": 2,
                "set": "Sword & Shield",
                "number": "009"
            },
            "garchomp_rare_010": {
                "name": "Garchomp",
                "type": "Fighting",
                "hp": 150,
                "rarity": "rare",
                "abilities": [
                    {
                        "name": "Dragon Claw",
                        "type": "attack",
                        "cost": ["Fighting", "Colorless"],
                        "damage": 80,
                        "effect": None
                    }
                ],
                "weakness": "Grass",
                "resistance": None,
                "retreat_cost": 1,
                "set": "Diamond & Pearl",
                "number": "010"
            },
            "gengar_vmax_011": {
                "name": "Gengar VMAX",
                "type": "Psychic",
                "hp": 320,
                "rarity": "ultra_rare",
                "abilities": [
                    {
                        "name": "Max Phantasm",
                        "type": "attack",
                        "cost": ["Psychic", "Psychic", "Colorless"],
                        "damage": 180,
                        "effect": "Put 3 damage counters on each of your opponent's Benched Pokemon."
                    }
                ],
                "weakness": "Darkness",
                "resistance": "Fighting",
                "retreat_cost": 2,
                "set": "Sword & Shield",
                "number": "011"
            },
            "machamp_v_012": {
                "name": "Machamp V",
                "type": "Fighting",
                "hp": 220,
                "rarity": "rare",
                "abilities": [
                    {
                        "name": "Dynamic Punch",
                        "type": "attack",
                        "cost": ["Fighting", "Fighting", "Colorless"],
                        "damage": 150,
                        "effect": "Flip a coin. If heads, your opponent's Active Pokemon is now Paralyzed."
                    }
                ],
                "weakness": "Psychic",
                "resistance": None,
                "retreat_cost": 3,
                "set": "Sword & Shield",
                "number": "012"
            },
            "gyarados_rare_013": {
                "name": "Gyarados",
                "type": "Water",
                "hp": 130,
                "rarity": "rare",
                "abilities": [
                    {
                        "name": "Hyper Beam",
                        "type": "attack",
                        "cost": ["Water", "Water", "Colorless"],
                        "damage": 80,
                        "effect": "Discard an Energy from your opponent's Active Pokemon."
                    }
                ],
                "weakness": "Lightning",
                "resistance": None,
                "retreat_cost": 2,
                "set": "Base Set",
                "number": "013"
            },
            "dragonite_v_014": {
                "name": "Dragonite V",
                "type": "Dragon",
                "hp": 230,
                "rarity": "ultra_rare",
                "abilities": [
                    {
                        "name": "Dragon Claw",
                        "type": "attack",
                        "cost": ["Grass", "Lightning", "Fire", "Water"],
                        "damage": 200,
                        "effect": None
                    }
                ],
                "weakness": "Fairy",
                "resistance": None,
                "retreat_cost": 2,
                "set": "Sword & Shield",
                "number": "014"
            },
            "eevee_common_015": {
                "name": "Eevee",
                "type": "Colorless",
                "hp": 60,
                "rarity": "common",
                "abilities": [
                    {
                        "name": "Tackle",
                        "type": "attack",
                        "cost": ["Colorless"],
                        "damage": 10,
                        "effect": None
                    }
                ],
                "weakness": "Fighting",
                "resistance": None,
                "retreat_cost": 1,
                "set": "Base Set",
                "number": "015"
            },
            "vaporeon_rare_016": {
                "name": "Vaporeon",
                "type": "Water",
                "hp": 100,
                "rarity": "rare",
                "abilities": [
                    {
                        "name": "Water Gun",
                        "type": "attack",
                        "cost": ["Water", "Colorless"],
                        "damage": 40,
                        "effect": None
                    }
                ],
                "weakness": "Lightning",
                "resistance": None,
                "retreat_cost": 1,
                "set": "Base Set",
                "number": "016"
            },
            "jolteon_rare_017": {
                "name": "Jolteon",
                "type": "Lightning",
                "hp": 70,
                "rarity": "rare",
                "abilities": [
                    {
                        "name": "Thunder",
                        "type": "attack",
                        "cost": ["Lightning", "Lightning"],
                        "damage": 50,
                        "effect": "Flip a coin. If tails, this Pokemon does 20 damage to itself."
                    }
                ],
                "weakness": "Fighting",
                "resistance": "Metal",
                "retreat_cost": 1,
                "set": "Base Set",
                "number": "017"
            },
            "flareon_rare_018": {
                "name": "Flareon",
                "type": "Fire",
                "hp": 80,
                "rarity": "rare",
                "abilities": [
                    {
                        "name": "Flamethrower",
                        "type": "attack",
                        "cost": ["Fire", "Fire"],
                        "damage": 60,
                        "effect": "Discard a Fire Energy attached to this Pokemon."
                    }
                ],
                "weakness": "Water",
                "resistance": None,
                "retreat_cost": 1,
                "set": "Base Set",
                "number": "018"
            },
            "rayquaza_vmax_019": {
                "name": "Rayquaza VMAX",
                "type": "Dragon",
                "hp": 320,
                "rarity": "secret_rare",
                "abilities": [
                    {
                        "name": "Max Burst",
                        "type": "attack",
                        "cost": ["Grass", "Lightning", "Fire", "Water"],
                        "damage": 300,
                        "effect": "Discard all Energy from this Pokemon."
                    }
                ],
                "weakness": "Fairy",
                "resistance": None,
                "retreat_cost": 3,
                "set": "Sword & Shield",
                "number": "019"
            },
            "mew_v_020": {
                "name": "Mew V",
                "type": "Psychic",
                "hp": 180,
                "rarity": "ultra_rare",
                "abilities": [
                    {
                        "name": "Psyshot",
                        "type": "attack",
                        "cost": ["Psychic"],
                        "damage": 30,
                        "effect": None
                    },
                    {
                        "name": "Genome Hacking",
                        "type": "ability",
                        "effect": "Once during your turn, you may use an attack from 1 of your opponent's Pokemon in play as this Pokemon's attack."
                    }
                ],
                "weakness": "Darkness",
                "resistance": "Fighting",
                "retreat_cost": 1,
                "set": "Sword & Shield",
                "number": "020"
            }
        }
