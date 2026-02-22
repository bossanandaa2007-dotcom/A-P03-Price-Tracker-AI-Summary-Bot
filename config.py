"""
Central configuration values for the Price Tracker project.
Update these values before running main.py.
"""

# Product page to track.
PRODUCT_URL = "https://example.com/product-page"

# CSS selectors used to scrape the product title and price.
# Update these selectors to match the target website's HTML.
TITLE_SELECTOR = "h1"
PRICE_SELECTOR = ".price"

# Local JSON file used to store the last known price.
PRICE_DATA_FILE = "price_data.json"

# OpenAI model used for AI summary generation.
OPENAI_MODEL = "gpt-4o-mini"

# Email settings (example values).
# For Gmail, use an App Password instead of your normal password.
SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587
SENDER_EMAIL = "your_email@gmail.com"
SENDER_PASSWORD = "your_app_password"
RECIPIENT_EMAIL = "recipient@gmail.com"
