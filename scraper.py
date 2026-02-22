"""
Scraper module:
- Fetches the product page
- Extracts title and price using CSS selectors
"""

import re

import requests
from bs4 import BeautifulSoup


def parse_price(price_text):
    """
    Convert a raw price string like "$1,299.99" into float 1299.99.
    """
    cleaned = re.sub(r"[^0-9.]", "", price_text)
    if cleaned.count(".") > 1:
        # Keep only the first decimal point if the string is messy.
        first_dot = cleaned.find(".")
        cleaned = cleaned[: first_dot + 1] + cleaned[first_dot + 1 :].replace(".", "")
    if not cleaned:
        raise ValueError("Price text did not contain a numeric value.")
    return float(cleaned)


def scrape_product(url, title_selector, price_selector):
    """
    Scrape product title and price from a URL.
    Returns:
        dict: {"title": str, "price": float, "raw_price": str}
    """
    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/123.0.0.0 Safari/537.36"
        )
    }

    response = requests.get(url, headers=headers, timeout=20)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    title_element = soup.select_one(title_selector)
    price_element = soup.select_one(price_selector)

    if title_element is None:
        raise ValueError(f"Could not find title with selector: {title_selector}")
    if price_element is None:
        raise ValueError(f"Could not find price with selector: {price_selector}")

    title = title_element.get_text(strip=True)
    raw_price = price_element.get_text(strip=True)
    price = parse_price(raw_price)

    return {"title": title, "price": price, "raw_price": raw_price}
