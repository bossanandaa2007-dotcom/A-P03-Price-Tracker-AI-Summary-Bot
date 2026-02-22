"""
Handles reading and writing price history in a JSON file.
"""

import json
import os


def load_previous_data(data_file):
    """
    Return saved data from JSON file.
    If file does not exist or is invalid, return None.
    """
    if not os.path.exists(data_file):
        return None

    try:
        with open(data_file, "r", encoding="utf-8") as file:
            data = json.load(file)
            return data if isinstance(data, dict) else None
    except (json.JSONDecodeError, OSError):
        return None


def get_record(data_store, bike_key):
    """
    Return stored record for a bike key.
    """
    if not data_store:
        return None
    return data_store.get(bike_key)


def save_record(data_file, bike_key, title, price, url, input_product, input_year):
    """
    Save latest bike data into JSON under the bike key.
    """
    existing = load_previous_data(data_file) or {}
    existing[bike_key] = {
        "title": title,
        "price": price,
        "url": url,
        "input_product": input_product,
        "input_year": input_year,
    }

    with open(data_file, "w", encoding="utf-8") as file:
        json.dump(existing, file, indent=2)


def is_price_dropped(previous_record, current_price):
    """
    Compare old and current price.
    Returns tuple: (dropped: bool, old_price: float or None)
    """
    if not previous_record or "price" not in previous_record:
        return False, None

    old_price = float(previous_record["price"])
    return current_price < old_price, old_price
