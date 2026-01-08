"""
Pack opening system for Poke Cards bot
"""
import random
from typing import List, Dict, Optional
from utils.card_manager import CardManager
from config import CARDS_PER_PACK, RARITY_WEIGHTS, PACK_TYPES

class PackManager:
    """Manages pack opening and card distribution"""
    
    @staticmethod
    def open_pack(pack_type: str = "standard") -> List[Dict]:
        """Open a pack and return list of cards"""
        cards = CardManager.get_all_cards()
        pack_cards = []
        
        # Group cards by rarity
        cards_by_rarity = {
            "common": [],
            "uncommon": [],
            "rare": [],
            "ultra_rare": [],
            "secret_rare": []
        }
        
        for card_id, card in cards.items():
            rarity = card.get("rarity", "common")
            if rarity in cards_by_rarity:
                cards_by_rarity[rarity].append((card_id, card))
        
        # Get pack type rarity weights
        pack_config = PACK_TYPES.get(pack_type, PACK_TYPES["standard"])
        rarity_weights = pack_config["rarity_weights"]
        
        # Generate pack based on rarity weights
        for _ in range(CARDS_PER_PACK):
            # Roll for rarity using pack-specific weights
            rarity = PackManager._roll_rarity(rarity_weights)
            
            # Select a random card of that rarity
            available_cards = cards_by_rarity.get(rarity, [])
            if available_cards:
                card_id, card = random.choice(available_cards)
                pack_cards.append({
                    "id": card_id,
                    **card
                })
            else:
                # Fallback to common if rarity not available
                if cards_by_rarity["common"]:
                    card_id, card = random.choice(cards_by_rarity["common"])
                    pack_cards.append({
                        "id": card_id,
                        **card
                    })
        
        return pack_cards
    
    @staticmethod
    def _roll_rarity(weights: Optional[Dict[str, float]] = None) -> str:
        """Roll for card rarity based on weights"""
        if weights is None:
            weights = RARITY_WEIGHTS
        
        rand = random.random()
        cumulative = 0
        
        for rarity, weight in weights.items():
            cumulative += weight
            if rand <= cumulative:
                return rarity
        
        return "common"  # Fallback
    
    @staticmethod
    def format_card_display(card: Dict, include_art: bool = True) -> str:
        """Format a card for display"""
        name = card.get("name", "Unknown")
        type_emoji = PackManager._get_type_emoji(card.get("type", ""))
        hp = card.get("hp", 0)
        rarity = card.get("rarity", "common")
        rarity_emoji = PackManager._get_rarity_emoji(rarity)
        art_url = card.get("art_url", "")
        
        abilities_text = ""
        abilities = card.get("abilities", [])
        for ability in abilities:
            if ability.get("type") == "attack":
                cost = " ".join([PackManager._get_type_emoji(c) for c in ability.get("cost", [])])
                damage = ability.get("damage", 0)
                effect = ability.get("effect", "")
                abilities_text += f"\n⚔️ **{ability.get('name')}** [{cost}] {damage} DMG"
                if effect:
                    abilities_text += f"\n   *{effect}*"
            elif ability.get("type") == "ability":
                abilities_text += f"\n✨ **{ability.get('name')}** (Ability)"
                if ability.get("effect"):
                    abilities_text += f"\n   *{ability.get('effect')}*"
        
        weakness = card.get("weakness", "None")
        resistance = card.get("resistance", "None")
        retreat = card.get("retreat_cost", 0)
        
        display = (
            f"{rarity_emoji} **{name}** {type_emoji}\n"
            f"❤️ HP: {hp}\n"
            f"{abilities_text}\n"
            f"⚡ Weakness: {weakness} | 🛡️ Resistance: {resistance} | 🏃 Retreat: {retreat}"
        )
        
        return display
    
    @staticmethod
    def get_card_art_url(card: Dict) -> Optional[str]:
        """Get card art URL"""
        return card.get("art_url")
    
    @staticmethod
    def _get_type_emoji(type_name: str) -> str:
        """Get emoji for Pokemon type"""
        type_emojis = {
            "Fire": "🔥",
            "Water": "💧",
            "Grass": "🌿",
            "Lightning": "⚡",
            "Psychic": "🔮",
            "Fighting": "👊",
            "Darkness": "🌑",
            "Metal": "⚙️",
            "Fairy": "✨",
            "Dragon": "🐉",
            "Colorless": "⚪"
        }
        return type_emojis.get(type_name, "❓")
    
    @staticmethod
    def _get_rarity_emoji(rarity: str) -> str:
        """Get emoji for card rarity"""
        rarity_emojis = {
            "common": "⚪",
            "uncommon": "🟢",
            "rare": "🔵",
            "ultra_rare": "🟣",
            "secret_rare": "⭐"
        }
        return rarity_emojis.get(rarity, "⚪")
