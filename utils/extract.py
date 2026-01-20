import requests
import pandas as pd
from bs4 import BeautifulSoup
from datetime import datetime
import time

def generate_url(page_index):
    return "https://fashion-studio.dicoding.dev/" if page_index == 1 else f"https://fashion-studio.dicoding.dev/page{page_index}"

def parse_product(item, scraped_time):
    """Parsing satu produk dari tag HTML dan waktu scraping"""
    try:
        name = item.find("h3", class_="product-title").text.strip()
        price_tag = item.find("span", class_="price")
        price = price_tag.text.strip() if price_tag else None

        rating = color = size = gender = None
        for p in item.find_all("p"):
            text = p.text.strip()
            if "Rating:" in text:
                rating = text.replace("Rating: ", "").split("/")[0]
            elif "Colors" in text:
                color = text
            elif "Size:" in text:
                size = text.replace("Size: ", "")
            elif "Gender:" in text:
                gender = text.replace("Gender: ", "")

        return {
            "Title": name,
            "Price": price,
            "Rating": rating,
            "Colors": color,
            "Size": size,
            "Gender": gender,
            "timestamp": scraped_time
        }
    except Exception as e:
        print(f"Gagal ekstrak produk: {e}")
        return None

def scrape_page(page_index):
    """Mengambil semua produk dari satu halaman berdasarkan nomor halaman"""
    url = generate_url(page_index)
    try:
        res = requests.get(url, timeout=10)
        res.raise_for_status()
    except requests.RequestException as e:
        print(f"Error halaman {page_index}: {e}")
        return []

    soup = BeautifulSoup(res.text, "html.parser")
    items = soup.find_all("div", class_="product-details")
    if not items:
        print(f"Tidak ada data di halaman {page_index}")
        return []

    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    products = [parse_product(item, now) for item in items]
    return [p for p in products if p is not None]

def scrape_all_pages(start=1, end=50):
    """Mengumpulkan data dari rentang halaman yang ditentukan"""
    all_data = []
    for page in range(start, end + 1):
        print(f"Mengambil data halaman {page}...")
        data = scrape_page(page)
        if not data:
            print(f"Hentikan proses - halaman {page} kosong atau error.")
            break
        all_data.extend(data)
        time.sleep(1)
    return pd.DataFrame(all_data)

