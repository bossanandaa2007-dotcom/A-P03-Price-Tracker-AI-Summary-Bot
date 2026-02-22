"""
Main script for Price Tracker + AI Summary Bot.
Run this file to execute the full workflow.
"""

from requests.exceptions import SSLError

from ai_summary import generate_summary
from config import (
    ALERT_RECEIVER_EMAIL,
    BIKEWALE_BASE_URL,
    BIKEWALE_SEARCH_PATH,
    DATA_FILE,
    EMAIL_ADDRESS,
    EMAIL_APP_PASSWORD,
    OPENAI_API_KEY,
    PRICE_SELECTOR,
    SMTP_PORT,
    SMTP_SERVER,
    TITLE_SELECTOR,
    VERIFY_SSL,
)
from email_sender import send_email
from price_checker import get_record, is_price_dropped, load_previous_data, save_record
from scraper import resolve_bikewale_bike_url, scrape_product


def ask_user_inputs():
    """
    Ask user for basic tracking inputs.
    """
    product_name = input("Enter product name (example: MT 15): ").strip()
    year = input("Enter model year (example: 2025): ").strip()
    return product_name, year


def main():
    # Step 0: Ask user inputs in terminal
    product_name, year = ask_user_inputs()
    bike_key = f"{product_name.lower().strip()}|{year.strip()}"

    # Step 1: Scrape current product details
    try:
        match = resolve_bikewale_bike_url(
            BIKEWALE_BASE_URL,
            BIKEWALE_SEARCH_PATH,
            product_name,
            year,
            verify_ssl=VERIFY_SSL,
        )
        product_url = match["url"]

        product = scrape_product(
            product_url,
            TITLE_SELECTOR,
            PRICE_SELECTOR,
            verify_ssl=VERIFY_SSL,
        )
    except SSLError as error:
        print("SSL certificate verification failed while opening product URL.")
        print("If this is your local network/certificate issue, set VERIFY_SSL=False in config.py.")
        print(f"Technical error: {error}")
        return

    except ValueError as error:
        print(f"Could not fetch bike details from BikeWale: {error}")
        return

    title = product["title"]
    current_price = product["price"]
    print(f"\nInput Product: {product_name}")
    print(f"Input Year: {year}")
    print(f"Matched BikeWale URL: {product_url}")
    print(f"Detected Product Page Title: {title}")
    print(f"Detected Current Price: {current_price:.2f}")

    # Step 2: Load previous saved data
    previous_data = load_previous_data(DATA_FILE) or {}
    previous_record = get_record(previous_data, bike_key)

    # First run or invalid data: save current price and exit
    if previous_record is None or "price" not in previous_record:
        save_record(
            DATA_FILE,
            bike_key,
            title,
            current_price,
            product_url,
            product_name,
            year,
        )
        print("No valid previous price found for this bike/year. Saved current price.")
        return

    # Step 3: Check if price has dropped
    dropped, old_price = is_price_dropped(previous_record, current_price)
    if not dropped:
        print("No price drop detected. Exiting.")
        return

    if not OPENAI_API_KEY or OPENAI_API_KEY == "your_openai_api_key":
        print("OpenAI key is not configured in config.py")
        print("Set OPENAI_API_KEY, then run again.")
        return

    # Step 4: Generate AI summary when price drops
    summary = generate_summary(title, old_price, current_price)

    # Step 5: Send email alert
    subject = f"Price Drop Alert: {title}"
    body = (
        "Price drop detected!\n\n"
        f"Product: {title}\n"
        f"Old Price: {old_price:.2f}\n"
        f"New Price: {current_price:.2f}\n"
        f"URL: {product_url}\n\n"
        f"AI Summary:\n{summary}\n"
    )
    send_email(
        smtp_server=SMTP_SERVER,
        smtp_port=SMTP_PORT,
        sender_email=EMAIL_ADDRESS,
        app_password=EMAIL_APP_PASSWORD,
        receiver_email=ALERT_RECEIVER_EMAIL,
        subject=subject,
        body=body,
    )
    print(f"Email alert sent to: {ALERT_RECEIVER_EMAIL}")

    # Step 6: Update stored price after successful alert
    save_record(
        DATA_FILE,
        bike_key,
        title,
        current_price,
        product_url,
        product_name,
        year,
    )
    print("Stored price updated.")


if __name__ == "__main__":
    main()
