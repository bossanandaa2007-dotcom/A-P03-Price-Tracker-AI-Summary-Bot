"""
Generates a short summary for price drop using OpenAI SDK.
"""

from openai import OpenAI

from config import OPENAI_API_KEY, OPENAI_MODEL


def generate_summary(title, old_price, new_price):
    """
    Return a short text summary about the price drop.
    """
    drop_amount = old_price - new_price
    drop_percent = (drop_amount / old_price) * 100 if old_price else 0

    prompt = (
        "Write a short and clear 2-3 sentence summary for a price drop alert.\n"
        f"Product: {title}\n"
        f"Old price: ${old_price:.2f}\n"
        f"New price: ${new_price:.2f}\n"
        f"Drop amount: ${drop_amount:.2f}\n"
        f"Drop percent: {drop_percent:.2f}%\n"
    )

    client = OpenAI(api_key=OPENAI_API_KEY)
    response = client.responses.create(model=OPENAI_MODEL, input=prompt)
    return response.output_text.strip()
