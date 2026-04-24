from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from bs4 import BeautifulSoup
import time
import json
import csv
from datetime import datetime

rss_urls = [
    "https://www.wired.com/feed/category/science/latest/rss",
    "https://www.wired.com/feed/category/business/latest/rss",
    "https://www.wired.com/feed/category/gear/latest/rss",
    "https://www.wired.com/feed/category/security/latest/rss",
    "https://www.wired.com/feed/category/culture/latest/rss"
]

# SETUP SELENIUM (HEADLESS BIAR CEPAT)
options = webdriver.ChromeOptions()
options.add_argument("--headless")
options.add_argument("--disable-gpu")

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

articles = []
seen_links = set()

try:
    for url in rss_urls:
        print(f"\nScraping (Selenium): {url}")

        driver.get(url)
        time.sleep(2)

        xml_content = driver.page_source
        soup = BeautifulSoup(xml_content, "xml")

        items = soup.find_all("item")

        for item in items:
            title = item.title.text if item.title else None
            link = item.link.text if item.link else None
            description = item.description.text if item.description else None

            if link in seen_links:
                continue
            seen_links.add(link)

            try:
                author = item.find("dc:creator").text
                author = f"By {author}"
            except:
                author = "By Unknown"

            scraped_at = datetime.now().isoformat()

            articles.append({
                "title": title,
                "url": link,
                "description": description,
                "author": author,
                "scraped_at": scraped_at
            })

            print(f"  ✔ {title}")

            if len(articles) >= 60:
                break

        if len(articles) >= 60:
            break

    print(f"\nTotal artikel: {len(articles)}")

    # SAVE
    with open('D:/Praktikum-IPBD/scraper_wired/data/wired_all.json', 'w', encoding='utf-8') as f:
        json.dump(articles, f, indent=4)

    with open('D:/Praktikum-IPBD/scraper_wired/data/wired_all.csv', 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=["title","url","description","author","scraped_at"])
        writer.writeheader()
        writer.writerows(articles)

    print("\n✅ Data berhasil disimpan (Selenium)!")

finally:
    driver.quit()