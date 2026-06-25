import pandas as pd
import requests
import os
import time
import random

PLIK_ZRODLOWY = 'dane_do_pobrania_zdjecia2.csv'
FOLDER_DOCELOWY = 'pobrane_wszystkie_fotki'

KOLUMNA_Z_FOTO = 'URL_zdjecia'

if not os.path.exists(FOLDER_DOCELOWY):
    os.makedirs(FOLDER_DOCELOWY)
    print(f"Utworzono folder: {FOLDER_DOCELOWY}")

# 1. Wczytywanie i czyszczenie danych
try:
    df = pd.read_csv(PLIK_ZRODLOWY)
    df = df[df[KOLUMNA_Z_FOTO].notna() & (df[KOLUMNA_Z_FOTO] != 'Brak')].reset_index(drop=True)
    print(f"Wczytano dane. Znaleziono {len(df)} linków do pobrania.")
except Exception as e:
    print(f"Błąd przy wczytywaniu pliku: {e}")
    exit()

headers = {
    'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
}

print("Zaczynam pobieranie... Możesz iść na kawę, to chwilę potrwa.")

# Pętla pobierania
for index, row in df.iterrows():
    img_url = row[KOLUMNA_Z_FOTO]

    nazwa_pliku = f"zdjecie_{row['ID']}.jpg"
    sciezka_pliku = os.path.join(FOLDER_DOCELOWY, nazwa_pliku)

    if os.path.exists(sciezka_pliku):
        continue

    try:
        response = requests.get(img_url, headers=headers, timeout=20, stream=True)

        if response.status_code == 200:
            with open(sciezka_pliku, 'wb') as f:
                for chunk in response.iter_content(1024):
                    f.write(chunk)

            if (index + 1) % 10 == 0:
                print(f"Pobrano {index + 1} z {len(df)}...")


            if (index + 1) % 100 == 0:
                print("Przerwa techniczna 15 sekund dla serwera...")
                time.sleep(15)

        time.sleep(random.uniform(1.5, 3.5))

    except Exception as e:
        print(f"Problem z wierszem {index} ({img_url}): {e}")
        time.sleep(5)
        continue

print(f"\nSukces! Wszystkie dostępne zdjęcia są w folderze: {FOLDER_DOCELOWY}")