# Weather Forecast Scraper

This project scrapes 30-day weather forecast data from AccuWeather using Selenium and BeautifulSoup.

## 📌 Features

- Retrieves:
  - Date
  - Temperature (F & C)
  - Weather Description
  - RealFeel
  - Humidity
- Converts Fahrenheit to Celsius
- Saves forecast data to a timestamped CSV file
- Designed for hourly execution (via cron or task scheduler)
- Compatible with Python 3.1+ (uses `.format()` instead of f-strings)

## 📦 Requirements

Install dependencies:
```bash
pip install -r requirements.txt


Run the script manually:

python weather_scraper.py


You can schedule it using Task Scheduler (Windows).

Example cron job (runs hourly):

0 * * * * /usr/bin/python3 /path/to/weather_scraper.py