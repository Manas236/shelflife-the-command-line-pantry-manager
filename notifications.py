import json
import os
from datetime import datetime, timedelta

def get_expiring_soon_items(data_file_path, threshold_hours=48):
    """
    Checks for items expiring within the specified threshold.
    
    Args:
        data_file_path (str): Path to the JSON inventory file.
        threshold_hours (int): Time frame in hours to check for expiration.
        
    Returns:
        list: A list of item dictionaries that are expiring soon.
    """
    if not os.path.exists(data_file_path):
        return []

    try:
        with open(data_file_path, 'r') as f:
            inventory = json.load(f)
    except (json.JSONDecodeError, IOError):
        return []

    now = datetime.now()
    deadline = now + timedelta(hours=threshold_hours)
    expiring_soon = []

    for item in inventory:
        expiry_date_str = item.get("expiry_date")
        if not expiry_date_str:
            continue
            
        try:
            expiry_date = datetime.strptime(expiry_date_str, "%Y-%m-%d")
            # If the expiry date is in the past or before the deadline
            if expiry_date <= deadline:
                expiring_soon.append(item)
        except ValueError:
            continue

    return expiring_soon

def format_notification_message(items):
    """
    Formats a list of expiring items into a user-friendly notification string.
    """
    if not items:
        return None

    lines = ["--- SHELFLIFE ALERT: ITEMS EXPIRING SOON ---"]
    for item in items:
        lines.append(f"- {item['name']} (Expires: {item['expiry_date']})")
    lines.append("--------------------------------------------")
    
    return "\n".join(lines)

def run_notification_check(data_file_path):
    """
    Orchestrates the check and prints to stdout if items are found.
    """
    items = get_expiring_soon_items(data_file_path)
    if items:
        print(format_notification_message(items))