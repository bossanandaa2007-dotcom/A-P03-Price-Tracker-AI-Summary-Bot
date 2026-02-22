# Price Tracker + AI Summary Bot

## What this project does

This beginner-friendly automation project:
- Takes bike name and model year from terminal input
- Finds matching bike details from **BikeWale only**
- Scrapes bike title and price from BikeWale
- Saves the last seen price in `data.json` (per bike + year)
- Checks if the price dropped compared to saved value
- If dropped:
  - Generates a short AI summary using OpenAI
  - Sends an email alert

## Project structure

```text
price_tracker_ai/
|
|-- main.py
|-- scraper.py
|-- price_checker.py
|-- ai_summary.py
|-- email_sender.py
|-- config.py
|-- data.json
|-- requirements.txt
`-- README.md
```

## Setup steps

1. Go to project folder:

```powershell
cd price_tracker_ai
```

2. (Optional but recommended) Create and activate virtual environment:

```powershell
python -m venv .venv
.venv\Scripts\activate
```

3. Install dependencies:

```powershell
pip install -r requirements.txt
```

## Configure email and OpenAI key

Open `config.py` and update:
- `BIKEWALE_BASE_URL`
- `BIKEWALE_SEARCH_PATH`
- `TITLE_SELECTOR`
- `PRICE_SELECTOR`
- `EMAIL_ADDRESS`
- `EMAIL_APP_PASSWORD`
- `ALERT_RECEIVER_EMAIL`
- `OPENAI_API_KEY`
- `VERIFY_SSL` (set `False` only if your local SSL certificates fail)

Important notes:
- For Gmail, use an App Password (not your normal Gmail password).
- OpenAI API key is required. Free credits depend on your OpenAI account status.
- If `OPENAI_API_KEY` or `EMAIL_APP_PASSWORD` is left as placeholder text, email alert will not work.

## How to run

From inside `price_tracker_ai`:

```powershell
python main.py
```

When script starts, it asks you:
- product name
- year

Then it:
- finds a matching BikeWale bike page
- prints matched URL + detected bike title + detected price

## Run commands (quick copy)

```powershell
cd price_tracker_ai
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

## Your current defaults in config.py

- `EMAIL_ADDRESS = "bossanandaa2007@gmail.com"`
- `ALERT_RECEIVER_EMAIL = "bossanandaa2007@gmail.com"`
- Source website is BikeWale (`https://www.bikewale.com`)

You still need to set:
- `EMAIL_APP_PASSWORD` (Gmail App Password)
- `OPENAI_API_KEY`

## How it behaves

- First run:
  - If no old price exists for that bike+year, current price is saved and script exits.
- Next runs:
  - If price did not drop, script prints a message and exits.
  - If price dropped, it generates AI summary, sends email, and updates `data.json`.

## SSL error fix

If you get:
- `SSLCertVerificationError`
- `CERTIFICATE_VERIFY_FAILED`

Then in `config.py` temporarily set:

```python
VERIFY_SSL = False
```

Use this only as a temporary workaround on your own machine/network.

## Why email may not be sent

Most common reasons:
- `EMAIL_APP_PASSWORD` is not set correctly in `config.py`
- `OPENAI_API_KEY` is missing or invalid in `config.py`
- price did not drop (email is sent only when drop is detected)
- Gmail blocked login because App Password/2FA is not configured

Note:
- If either `OPENAI_API_KEY` or `EMAIL_APP_PASSWORD` is missing, alert flow will not complete.
