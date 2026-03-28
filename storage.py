import json
import os
from datetime import datetime
from typing import List, Dict, Optional

class StorageManager:
    def __init__(self, file_path: str = "pantry.json"):
        self.file_path = file_path
        self._ensure_file_exists()

    def _ensure_file_exists(self):
        if not os.path.exists(self.file_path):
            with open(self.file_path, 'w') as f:
                json.dump([], f)

    def load_inventory(self) -> List[Dict]:
        try:
            with open(self.file_path, 'r') as f:
                return json.load(f)
        except (json.JSONDecodeError, IOError):
            return []

    def save_inventory(self, inventory: List[Dict]):
        with open(self.file_path, 'w') as f:
            json.dump(inventory, f, indent=4)

    def add_item(self, name: str, expiry_date: str, purchase_date: Optional[str] = None):
        inventory = self.load_inventory()
        item = {
            "id": len(inventory) + 1,
            "name": name,
            "purchase_date": purchase_date or datetime.now().strftime("%Y-%m-%d"),
            "expiry_date": expiry_date
        }
        inventory.append(item)
        self.save_inventory(inventory)

    def remove_item(self, item_id: int) -> bool:
        inventory = self.load_inventory()
        new_inventory = [item for item in inventory if item["id"] != item_id]
        
        if len(new_inventory) == len(inventory):
            return False
            
        self.save_inventory(new_inventory)
        return True

    def get_expiring_soon(self, hours: int = 48) -> List[Dict]:
        inventory = self.load_inventory()
        now = datetime.now()
        expiring = []
        
        for item in inventory:
            try:
                expiry = datetime.strptime(item["expiry_date"], "%Y-%m-%d")
                delta = (expiry - now).total_seconds() / 3600
                if 0 <= delta <= hours:
                    expiring.append(item)
            except ValueError:
                continue
                
        return expiring

    def get_all(self) -> List[Dict]:
        return self.load_inventory()