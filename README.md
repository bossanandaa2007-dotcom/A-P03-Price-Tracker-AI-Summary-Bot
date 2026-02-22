# Price Tracker + AI Summary Bot

Simple Python project that:
- Scrapes a product title and price from a URL
- Stores the last price in a local JSON file
- Detects if price dropped
- If dropped, generates an AI summary and sends an email alert

## Project Structure

- `scraper.py`: Fetch product page and extract title/price
- `price_checker.py`: Load/save price JSON and detect drop
- `ai_summary.py`: Generate short AI summary with OpenAI
- `email_sender.py`: Send alert email with `smtplib`
- `config.py`: All configurable values
- `main.py`: Runs the complete flow

## Requirements

- Python 3.9+
- Internet access
- OpenAI API key
- SMTP credentials (example: Gmail App Password)

## Setup

1. Install dependencies:

```bash
pip install -r requirements.txt
```

2. Set your OpenAI API key:

Windows PowerShell:
```powershell
$env:OPENAI_API_KEY="your_openai_api_key"
```

macOS/Linux:
```bash
export OPENAI_API_KEY="your_openai_api_key"
```

3. Update `config.py`:
- `PRODUCT_URL`
- `TITLE_SELECTOR`
- `PRICE_SELECTOR`
- `SENDER_EMAIL`
- `SENDER_PASSWORD`
- `RECIPIENT_EMAIL`

## Run

```bash
python main.py
```

## How It Works

1. `main.py` scrapes the current product title and price.
2. It reads the previous price from `price_data.json` (if file exists).
3. If current price is lower than previous price:
- Generate a short AI summary using OpenAI
- Send an email alert with old/new price and summary
4. Save the latest price to `price_data.json`.

## Notes

- Many shopping sites have anti-bot protections. You may need to adjust CSS selectors.
- For Gmail, use an App Password instead of your regular password.
- Keep credentials private and do not commit real secrets to git.
