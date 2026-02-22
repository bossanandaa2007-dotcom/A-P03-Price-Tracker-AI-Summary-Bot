"""
Main entry point for the Price Tracker + AI Summary Bot.
Run with: python main.py
"""

from ai_summary import generate_price_drop_summary
from config import (
    PRICE_DATA_FILE,
    PRICE_SELECTOR,
    PRODUCT_URL,
    RECIPIENT_EMAIL,
    SENDER_EMAIL,
    SENDER_PASSWORD,
    SMTP_PORT,
    SMTP_SERVER,
    TITLE_SELECTOR,
)
from email_sender import send_email_alert
from price_checker import check_price_drop, load_previous_price, save_current_price
from scraper import scrape_product


def main():
    # Step 1: Scrape current title and price.
    product = scrape_product(PRODUCT_URL, TITLE_SELECTOR, PRICE_SELECTOR)
    title = product["title"]
    current_price = product["price"]

    print(f"Product: {title}")
    print(f"Current price: ${current_price:.2f}")

    # Step 2: Load previous price and compare.
    previous_data = load_previous_price(PRICE_DATA_FILE)
    dropped, old_price = check_price_drop(previous_data, current_price)

    if old_price is None:
        print("No previous price found. Saving current price for next run.")
    elif dropped:
        print(f"Price dropped from ${old_price:.2f} to ${current_price:.2f}")

        # Step 3: Generate AI summary for the drop.
        summary = generate_price_drop_summary(title, old_price, current_price)
        print("AI summary generated.")

        # Step 4: Send email alert.
        subject = f"Price Drop Alert: {title}"
        body = (
            f"Good news! The price has dropped.\n\n"
            f"Product: {title}\n"
            f"Old price: ${old_price:.2f}\n"
            f"New price: ${current_price:.2f}\n"
            f"URL: {PRODUCT_URL}\n\n"
            f"AI Summary:\n{summary}\n"
        )
        send_email_alert(
            smtp_server=SMTP_SERVER,
            smtp_port=SMTP_PORT,
            sender_email=SENDER_EMAIL,
            sender_password=SENDER_PASSWORD,
            recipient_email=RECIPIENT_EMAIL,
            subject=subject,
            body=body,
        )
        print(f"Email alert sent to {RECIPIENT_EMAIL}")
    else:
        print("No price drop detected.")

    # Step 5: Always store current price for next comparison.
    save_current_price(PRICE_DATA_FILE, title, current_price, PRODUCT_URL)
    print(f"Saved latest price to {PRICE_DATA_FILE}")


if __name__ == "__main__":
    main()
