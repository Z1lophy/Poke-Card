"""
User data management for Poke Cards bot
"""
import json
import os
from typing import Dict, Optional
from config import USERS_DIR

class UserManager:
    """Manages user data and inventory"""
    
    @staticmethod
    def get_user_file(user_id: int) -> str:
        """Get path to user's data file"""
        return f"{USERS_DIR}/{user_id}.json"
    
    @staticmethod
    def get_user_data(user_id: int) -> Dict:
        """Get user's data, create if doesn't exist"""
        user_file = UserManager.get_user_file(user_id)
        
        if os.path.exists(user_file):
            with open(user_file, 'r') as f:
                return json.load(f)
        else:
            # Create new user data
            default_data = {
                "user_id": user_id,
                "coins": 100,  # Starting coins
                "packs": 1,    # Starting pack
                "cards": {},   # card_id: quantity
                "daily_streak": 0,
                "last_daily": None,
                "total_cards_opened": 0
            }
            UserManager.save_user_data(user_id, default_data)
            return default_data
    
    @staticmethod
    def save_user_data(user_id: int, data: Dict):
        """Save user's data to file"""
        user_file = UserManager.get_user_file(user_id)
        os.makedirs(USERS_DIR, exist_ok=True)
        
        with open(user_file, 'w') as f:
            json.dump(data, f, indent=2)
    
    @staticmethod
    def add_coins(user_id: int, amount: int):
        """Add coins to user's account"""
        data = UserManager.get_user_data(user_id)
        data["coins"] = data.get("coins", 0) + amount
        UserManager.save_user_data(user_id, data)
    
    @staticmethod
    def remove_coins(user_id: int, amount: int) -> bool:
        """Remove coins from user's account. Returns True if successful"""
        data = UserManager.get_user_data(user_id)
        if data.get("coins", 0) >= amount:
            data["coins"] -= amount
            UserManager.save_user_data(user_id, data)
            return True
        return False
    
    @staticmethod
    def add_pack(user_id: int, amount: int = 1):
        """Add pack(s) to user's inventory"""
        data = UserManager.get_user_data(user_id)
        data["packs"] = data.get("packs", 0) + amount
        UserManager.save_user_data(user_id, data)
    
    @staticmethod
    def remove_pack(user_id: int) -> bool:
        """Remove one pack from user's inventory. Returns True if successful"""
        data = UserManager.get_user_data(user_id)
        if data.get("packs", 0) > 0:
            data["packs"] -= 1
            UserManager.save_user_data(user_id, data)
            return True
        return False
    
    @staticmethod
    def add_card(user_id: int, card_id: str, quantity: int = 1):
        """Add card(s) to user's collection"""
        data = UserManager.get_user_data(user_id)
        if "cards" not in data:
            data["cards"] = {}
        data["cards"][card_id] = data["cards"].get(card_id, 0) + quantity
        data["total_cards_opened"] = data.get("total_cards_opened", 0) + quantity
        UserManager.save_user_data(user_id, data)
    
    @staticmethod
    def get_user_collection(user_id: int) -> Dict[str, int]:
        """Get user's card collection"""
        data = UserManager.get_user_data(user_id)
        return data.get("cards", {})
