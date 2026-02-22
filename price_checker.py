"""
Price checker module:
- Reads and writes the previous price from/to JSON
- Compares previous and current price
"""

import json
import os


def load_previous_price(file_path):
    """
    Load previous price data from JSON.
    Returns None if the file does not exist or is invalid.
    """
    if not os.path.exists(file_path):
        return None

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            data = json.load(file)
        return data
    except (json.JSONDecodeError, OSError):
        return None


def save_current_price(file_path, title, price, url):
    """
    Save current product data to JSON.
    """
    data = {
        "title": title,
        "price": price,
        "url": url,
    }
    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=2)


def check_price_drop(previous_data, current_price):
    """
    Compare previous and current price.
    Returns:
        tuple: (is_dropped, previous_price)
    """
    if not previous_data or "price" not in previous_data:
        return False, None

    previous_price = previous_data["price"]
    return current_price < previous_price, previous_price
