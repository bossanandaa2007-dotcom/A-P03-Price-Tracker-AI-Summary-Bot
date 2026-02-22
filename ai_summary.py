"""
AI summary module:
- Generates a short explanation of the price drop using OpenAI SDK
"""

from openai import OpenAI

from config import OPENAI_MODEL


def generate_price_drop_summary(title, old_price, new_price):
    """
    Generate a concise AI summary for a detected price drop.
    """
    price_change = old_price - new_price
    percent_change = (price_change / old_price) * 100 if old_price else 0

    prompt = (
        "Write a short 2-3 sentence alert summary for a product price drop.\n"
        f"Product: {title}\n"
        f"Previous price: ${old_price:.2f}\n"
        f"Current price: ${new_price:.2f}\n"
        f"Drop amount: ${price_change:.2f} ({percent_change:.2f}%)\n"
        "Tone: clear and helpful."
    )

    client = OpenAI()

    response = client.responses.create(
        model=OPENAI_MODEL,
        input=prompt,
    )

    return response.output_text.strip()
