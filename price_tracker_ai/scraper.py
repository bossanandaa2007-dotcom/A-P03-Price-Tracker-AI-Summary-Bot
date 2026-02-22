"""
Scrapes bike details from BikeWale.
"""

from difflib import SequenceMatcher
import re
from urllib.parse import urljoin, urlparse

import requests
from bs4 import BeautifulSoup


def _normalize(text):
    return re.sub(r"[^a-z0-9]+", " ", text.lower()).strip()


def _parse_price(price_text):
    """
    Convert price text to float.
    Supports common forms like:
    - '$1,299.99'
    - 'Rs. 1.70 Lakh'
    """
    text = price_text.strip().lower().replace(",", "")
    match = re.search(r"(\d+(?:\.\d+)?)", text)
    if not match:
        raise ValueError("Could not parse price from page.")
    value = float(match.group(1))

    # Handle Indian units if present.
    if "lakh" in text:
        value *= 100000
    elif "crore" in text:
        value *= 10000000

    return value


def _extract_price_text_with_fallback(soup, price_selector):
    """
    Try configured selector first, then fallback to a simple text search.
    """
    price_tag = soup.select_one(price_selector)
    if price_tag is not None:
        return price_tag.get_text(" ", strip=True)

    page_text = soup.get_text(" ", strip=True)
    # Common currency patterns.
    patterns = [
        r"(?:rs\.?|inr)\s*[\d,]+(?:\.\d+)?\s*(?:lakh|crore)?",
        r"[\u20b9]\s*[\d,]+(?:\.\d+)?\s*(?:lakh|crore)?",
        r"\$\s*[\d,]+(?:\.\d+)?",
    ]
    for pattern in patterns:
        match = re.search(pattern, page_text, flags=re.IGNORECASE)
        if match:
            return match.group(0)
    raise ValueError(f"Price not found with selector: {price_selector}")


def _score_candidate(query_text, year_text, candidate_text):
    query_norm = _normalize(query_text)
    candidate_norm = _normalize(candidate_text)
    base = SequenceMatcher(None, query_norm, candidate_norm).ratio()

    score = base
    for token in query_norm.split():
        if token in candidate_norm:
            score += 0.12
    if year_text and year_text in candidate_norm:
        score += 0.25
    return score


def resolve_bikewale_bike_url(base_url, search_path, product_name, year, verify_ssl=True):
    """
    Find the best matching BikeWale bike page URL for a given bike name/year.
    """
    search_url = urljoin(base_url, search_path)
    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/124.0.0.0 Safari/537.36"
        )
    }

    response = requests.get(search_url, headers=headers, timeout=25, verify=verify_ssl)
    response.raise_for_status()
    soup = BeautifulSoup(response.text, "html.parser")

    candidates = []
    for anchor in soup.find_all("a", href=True):
        href = anchor["href"].strip()
        text = anchor.get_text(" ", strip=True)
        full_url = urljoin(base_url, href)
        path = urlparse(full_url).path.lower()

        # Keep only likely bike detail pages.
        if "-bikes/" not in path:
            continue
        if path.endswith("/news/") or "/news/" in path:
            continue

        candidate_text = f"{text} {path}"
        score = _score_candidate(product_name, year, candidate_text)
        candidates.append((score, full_url, text))

    if not candidates:
        raise ValueError("No bike links found on BikeWale search page.")

    candidates.sort(key=lambda item: item[0], reverse=True)
    best_score, best_url, best_text = candidates[0]
    if best_score < 0.35:
        raise ValueError(
            "Could not confidently match your bike on BikeWale. "
            "Try a more specific bike name."
        )

    return {"url": best_url, "label": best_text, "score": best_score}


def scrape_product(url, title_selector, price_selector, verify_ssl=True):
    """
    Fetch product page and return title + numeric price.
    """
    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/124.0.0.0 Safari/537.36"
        )
    }

    response = requests.get(url, headers=headers, timeout=20, verify=verify_ssl)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")
    title_tag = soup.select_one(title_selector)

    if title_tag is None:
        raise ValueError(f"Title not found with selector: {title_selector}")

    title = title_tag.get_text(strip=True)
    price_text = _extract_price_text_with_fallback(soup, price_selector)
    price_value = _parse_price(price_text)

    return {"title": title, "price": price_value, "price_text": price_text}
