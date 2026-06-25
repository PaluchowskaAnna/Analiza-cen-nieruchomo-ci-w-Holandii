import requests
from bs4 import BeautifulSoup
import pandas as pd
import time
import random
import os

INPUT_FILE = 'wszystkie_linki_ogloszen.txt'
OUTPUT_FILE = 'wszystkie_fotki.csv'
LIMIT = 50000

headers = {
    'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
    'Accept-Language': 'pl-PL,pl;q=0.9,en-US;q=0.8,en;q=0.7',
}

# 1. Wczytanie linków
if not os.path.exists(INPUT_FILE):
    print(f"Błąd: Nie znaleziono pliku {INPUT_FILE}")
    exit()

with open(INPUT_FILE, 'r') as file:
    wszystkie_linki = file.read().splitlines()

linki_testowe = wszystkie_linki[:LIMIT]
print(f"Rozpoczynam pobieranie URL zdjęć dla {len(linki_testowe)} ogłoszeń...")

dane_batch = []

# 2. Uruchomienie sesji
session = requests.Session()
session.headers.update(headers)

for index, url in enumerate(linki_testowe):
    try:
        response = session.get(url, timeout=15)

        if response.status_code == 200:
            soup = BeautifulSoup(response.text, 'lxml')

            img_url = "Brak"
            og_image = soup.find("meta", property="og:image")

            if og_image and og_image.get("content"):
                img_url = og_image["content"]
            else:
                # Rezerwa: Szukamy obrazka z klasą galerii
                galeria = soup.find('img', class_='sp-image')
                if galeria:
                    img_url = galeria.get('src') or galeria.get('data-src')

            dane_batch.append({
                'URL_ogloszenia': url,
                'URL_zdjecia': img_url
            })

        elif response.status_code == 429:
            print("Zostałeś tymczasowo zablokowany (Too Many Requests). Czekam 5 minut...")
            time.sleep(300)
            continue

        # Co 100 rekordów zapisujemy do pliku
        if (index + 1) % 100 == 0:
            df_temp = pd.DataFrame(dane_batch)
            # Tryb 'a' (append) dopisuje dane do pliku, zamiast go nadpisywać
            header_condition = not os.path.exists(OUTPUT_FILE)
            df_temp.to_csv(OUTPUT_FILE, mode='a', index=False, header=header_condition, encoding='utf-8')

            dane_batch = []  # Czyścimy listę, by nie zapychać RAM-u
            print(f"Zapisano postęp: {index + 1} / {LIMIT}")

        # LOSOWE OPÓŹNIENIE
        time.sleep(random.uniform(0.4, 0.9))

    except Exception as e:
        print(f"Błąd przy {url}: {e}")
        time.sleep(5)
        continue

if dane_batch:
    pd.DataFrame(dane_batch).to_csv(OUTPUT_FILE, mode='a', index=False, header=not os.path.exists(OUTPUT_FILE))

print(f"Zakończono! Wyniki znajdziesz w pliku: {OUTPUT_FILE}")

df_zdjecia = pd.read_csv('wszystkie_zdjecia_ogloszen.csv')
