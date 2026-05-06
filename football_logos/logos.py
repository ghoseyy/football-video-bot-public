from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
import time
import os
import requests

BASE_URL = "https://football-logos.cc"
SAVE_DIR = "football_logos"
os.makedirs(SAVE_DIR, exist_ok=True)

options = Options()
options.add_argument("--headless")  # run headless browser

driver = webdriver.Chrome(options=options)
driver.get(BASE_URL)

# Scroll down slowly to load all logos
SCROLL_PAUSE_TIME = 1.0

last_height = driver.execute_script("return document.body.scrollHeight")

while True:
    driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
    time.sleep(SCROLL_PAUSE_TIME)
    new_height = driver.execute_script("return document.body.scrollHeight")
    if new_height == last_height:
        break
    last_height = new_height

# After scrolling all, parse page source with BeautifulSoup
from bs4 import BeautifulSoup
soup = BeautifulSoup(driver.page_source, "html.parser")
driver.quit()

logos = soup.find_all("img", {"srcset": True})
print(f"Found {len(logos)} logos after scrolling.")

def download_image(url, path):
    try:
        r = requests.get(url, timeout=10)
        if r.status_code == 200:
            with open(path, 'wb') as f:
                f.write(r.content)
            print(f"✅ Downloaded: {path}")
        else:
            print(f"❌ Failed to download {url}")
    except Exception as e:
        print(f"❌ Error: {e} on {url}")

count = 0
for img in logos:
    srcset = img['srcset']
    largest_url = srcset.strip().split(',')[-1].split()[0]
    if not largest_url.startswith("http"):
        img_url = BASE_URL + largest_url
    else:
        img_url = largest_url
    img_name = img_url.split("/")[-1]
    save_path = os.path.join(SAVE_DIR, img_name)

    if not os.path.exists(save_path):
        download_image(img_url, save_path)
        count += 1

print(f"\n✅ Total logos downloaded: {count}")
