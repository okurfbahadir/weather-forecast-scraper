import os
import time
import datetime
import json
import re
import pandas as pd
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from bs4 import BeautifulSoup

def f_to_c(f):
    return round((f - 32) * 5.0 / 9.0, 1)

def fetch_daily_forecast(accu_url):
    options = Options()
    options.add_argument("--headless")
    browser = webdriver.Chrome(options=options)
    browser.get(accu_url)
    time.sleep(5)

    source = browser.page_source
    browser.quit()

    soup = BeautifulSoup(source, "html.parser")
    scripts = soup.find_all('script')

    json_text = ""
    for script in scripts:
        if "window.__data" in script.text:
            json_text = script.text
            break
    if not json_text:
        raise RuntimeError("Forecast JSON data not found in page.")

    match = re.search(r'\("({.+})"\)', json_text)
    if not match:
        raise RuntimeError("Could not extract JSON object.")

    payload = match.group(1).replace('\\"', '"')
    payload = json.loads(payload)

    cfg = payload['dal']['getSunV3DailyForecastWithHeadersUrlConfig']
    inner = list(cfg.values())[1]['data']
    days = inner['dailyForecasts']
    dayparts = inner['daypart']

    results = []
    for day, dp in zip(days, dayparts):
        date = day.get('date')
        temp_f = day.get('temperatureMax')
        phrase = day.get('phrase')
        realfeel = day.get('realFeelTemperatureMax')
        humidity = dp.get('humidity', {}).get('max')  # approximate

        results.append({
            'Date': date,
            'High (F)': temp_f,
            'High (C)': f_to_c(temp_f) if temp_f is not None else None,
            'Weather': phrase,
            'RealFeel (F)': realfeel,
            'RealFeel (C)': f_to_c(realfeel) if realfeel is not None else None,
            'Humidity (%)': humidity
        })
    return results

def save_to_csv(data):
    df = pd.DataFrame(data)
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    if not os.path.exists("output"):
        os.makedirs("output")
    filename = "output/weather_report_{}.csv".format(timestamp)
    df.to_csv(filename, index=False)
    print("Saved to {}".format(filename))

if __name__ == "__main__":
    url = "https://www.accuweather.com/en/us/new-york/10007/daily-weather-forecast/349727"  # kendi lokasyonun URL’sini buraya koy
    data = fetch_daily_forecast(url)
    save_to_csv(data)