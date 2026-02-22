"""
Configuration file for the Price Tracker + AI Summary Bot.
Update these values before running the project.
"""

# BikeWale source settings
BIKEWALE_BASE_URL = "https://www.bikewale.com"
BIKEWALE_SEARCH_PATH = "/new-bike-search/"

# CSS selectors for scraping (update to match your target website)
TITLE_SELECTOR = "h1"
PRICE_SELECTOR = "[class*='price'], [data-track*='price'], [data-track-label*='price']"

# Local data storage
DATA_FILE = "data.json"

# SSL verification for requests.
# Keep True for normal secure behavior.
# Set False only if your machine/network SSL certificates are misconfigured.
VERIFY_SSL = True

# Email settings
SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587
EMAIL_ADDRESS = "bossanandaa2007@gmail.com"
EMAIL_APP_PASSWORD = "your_app_password"
ALERT_RECEIVER_EMAIL = "bossanandaa2007@gmail.com"

# OpenAI settings
OPENAI_API_KEY = "your_openai_api_key"
OPENAI_MODEL = "gpt-4o-mini"
