import json
import os
from datetime import datetime
from typing import List, Dict

def format_date(date_str: str) -> str:
    """Standardizes date input to YYYY-MM-DD."""
    try:
        return datetime.strptime(date_str, "%Y-%m-%d").strftime("%Y-%m-%d")
    except ValueError:
        raise ValueError("Invalid date format. Please use YYYY-MM-DD.")

def colorize(text: str, color_code: str) -> str:
    """Wraps text in ANSI color codes."""
    colors = {
        "red": "\033[91m",
        "yellow": "\033[93m",
        "green": "\033[92m",
        "reset": "\033[0m"
    }
    return f"{colors.get(color_code, '')}{text}{colors.get('reset')}"

def get_urgency_color(days_left: int) -> str:
    """Returns color based on proximity to expiration."""
    if days_left < 0:
        return "red"
    if days_left <= 2:
        return "red"
    if days_left <= 5:
        return "yellow"
    return "green"

def format_inventory_table(items: List[Dict]) -> str:
    """Generates a formatted string representation of the pantry inventory."""
    if not items:
        return "Your pantry is empty!"

    header = f"{'ID':<5} | {'Item':<20} | {'Expires':<12} | {'Status'}"
    separator = "-" * len(header)
    rows = [header, separator]

    today = datetime.now()

    for i, item in enumerate(items):
        expiry_date = datetime.strptime(item['expiry_date'], "%Y-%m-%d")
        days_left = (expiry_date - today).days
        
        status_text = f"{days_left} days left" if days_left >= 0 else "EXPIRED"
        color = get_urgency_color(days_left)
        
        row = f"{i:<5} | {item['name']:<20} | {item['expiry_date']:<12} | {status_text}"
        rows.append(colorize(row, color))

    return "\n".join(rows)

def validate_item_data(data: dict) -> bool:
    """Validates structure of grocery item."""
    required = {'name', 'purchase_date', 'expiry_date'}
    return all(key in data for key in required)