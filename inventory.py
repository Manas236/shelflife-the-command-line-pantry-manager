import json
import os
from datetime import datetime, timedelta

DATA_FILE = "pantry.json"

def load_inventory():
    if not os.path.exists(DATA_FILE):
        return []
    try:
        with open(DATA_FILE, 'r') as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError):
        return []

def save_inventory(inventory):
    with open(DATA_FILE, 'w') as f:
        json.dump(inventory, f, indent=4)

def add_item(name, expiry_date):
    inventory = load_inventory()
    inventory.append({
        "name": name,
        "expiry_date": expiry_date,
        "added_date": datetime.now().strftime("%Y-%m-%d")
    })
    save_inventory(inventory)
    print(f"Added {name} (Expires: {expiry_date})")

def remove_item(name):
    inventory = load_inventory()
    original_count = len(inventory)
    inventory = [item for item in inventory if item['name'].lower() != name.lower()]
    if len(inventory) < original_count:
        save_inventory(inventory)
        print(f"Removed {name} from inventory.")
    else:
        print(f"Item '{name}' not found.")

def get_status_color(expiry_str):
    expiry_date = datetime.strptime(expiry_str, "%Y-%m-%d")
    today = datetime.now()
    delta = (expiry_date - today).days

    if delta < 0:
        return "RED (EXPIRED)"
    elif delta <= 2:
        return "YELLOW (USE SOON)"
    else:
        return "GREEN (FRESH)"

def list_inventory():
    inventory = load_inventory()
    if not inventory:
        print("Pantry is empty.")
        return

    print(f"{'Item':<20} | {'Expires':<12} | {'Status'}")
    print("-" * 50)
    for item in inventory:
        status = get_status_color(item['expiry_date'])
        print(f"{item['name']:<20} | {item['expiry_date']:<12} | {status}")

def get_urgent_items():
    inventory = load_inventory()
    today = datetime.now()
    threshold = today + timedelta(hours=48)
    
    urgent = [item for item in inventory if datetime.strptime(item['expiry_date'], "%Y-%m-%d") <= threshold]
    
    if urgent:
        print("\n--- URGENT: CONSUME WITHIN 48 HOURS ---")
        for item in urgent:
            print(f"- {item['name']} (Expires: {item['expiry_date']})")
    else:
        print("\nNo items expiring in the next 48 hours.")