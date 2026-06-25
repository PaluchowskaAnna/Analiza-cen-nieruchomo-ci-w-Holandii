"""
Opis modułu: Scrapowanie danych

Autor: Anna Paluchowska
Licencja: MIT
"""
__author__ = "Anna Paluchowska"
__license__ = "MIT"


import requests
import os
import time
from bs4 import BeautifulSoup
import pandas as pd
import openpyxl


class ScraperDomek:
    def __init__(self):
        self.headers = {
            'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
            'accept-language': 'pl-PL,pl;q=0.9,en-US;q=0.8,en;q=0.7',
            'cache-control': 'max-age=0',
            'priority': 'u=0, i',
            'sec-ch-ua': '"Not(A:Brand";v="8", "Chromium";v="144", "Google Chrome";v="144"',
            'sec-ch-ua-mobile': '?0',
            'sec-ch-ua-platform': '"macOS"',
            'sec-fetch-dest': 'document',
            'sec-fetch-mode': 'navigate',
            'sec-fetch-site': 'none',
            'sec-fetch-user': '?1',
            'upgrade-insecure-requests': '1',
            'user-agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36',
        }
        self.base_url = "https://szukaj.domek.nl"

    def wykonaj_test_polaczenia(self):
        """Pobiera stronę główną i zapisuje do szukajdomek.txt"""
        params = {'address': ''}
        req = requests.get('https://szukaj.domek.nl/site/nieruchomosci', params=params, headers=self.headers)

        print(req.text)
        print(req.status_code)

        with open("szukajdomek.txt", "w", encoding="utf-8") as f:
            f.write(req.text)

    def przygotuj_liste_stron(self):
        """Generuje linki od 1 do 2315 i zapisuje do stronki.txt"""
        lista_stron = []
        for i in range(1, 2315):
            url = f"https://szukaj.domek.nl/holandia?page={i}"
            lista_stron.append(url)

        with open("stronki.txt", "w", encoding="utf-8") as f:
            for link in lista_stron:
                f.write(link + "\n")

    def pobierz_pliki_html(self):
        """Pobiera strony z pliku stronki.txt i zapisuje jako pliki HTML.
        Zapisuje je do folderu strony_2314, aby kolejny krok zadziałał poprawnie."""
        if not os.path.exists("strony_2314"):
            os.makedirs("strony_2314")

        with open("stronki.txt", "r") as f:
            linki = f.readlines()

        for i in range(len(linki)):
            url = linki[i].strip()
            response = requests.get(url, headers=self.headers)

            nazwa_pliku = f"strony_2314/strona_{i + 1}.html"
            with open(nazwa_pliku, "w", encoding="utf-8") as f:
                f.write(response.text)

            time.sleep(1)

    def wyciagnij_linki_ogloszen(self):
        """Czyta pobrane pliki HTML z folderu, wyciąga linki ofert i zapisuje do pliku TXT."""
        folder_path = "strony_2314"
        lista_linkow = []

        # Pętla przez każdy plik w folderze
        pliki = [f for f in os.listdir(folder_path) if f.endswith(".html")]

        for filename in pliki:
            full_path = os.path.join(folder_path, filename)

            with open(full_path, "r", encoding="utf-8") as file:
                content = file.read()
                soup = BeautifulSoup(content, "lxml")

                oferty = soup.find_all("div", attrs={"data-key": True})

                for oferta in oferty:
                    a_tag = oferta.find("a", class_="gobtn")

                    if a_tag and a_tag.has_attr('href'):
                        href = a_tag["href"]

                        if href.startswith("/"):
                            pelny_url = self.base_url + href
                        else:
                            pelny_url = href

                        if pelny_url not in lista_linkow:
                            lista_linkow.append(pelny_url)

        with open("wszystkie_linki_ogloszen.txt", "w", encoding="utf-8") as f:
            for link in lista_linkow:
                f.write(link + "\n")

    def tworz_baze_final(self):
        """Punkt 8: Odwiedza każdy link, pobiera dane i zapisuje do pliku baza_final.xlsx"""
        with open('wszystkie_linki_ogloszen.txt', 'r') as file:
            linki = file.read().splitlines()

        dane_nieruchomosci = []

        for index, url in enumerate(linki):
            try:
                response = requests.get(url, headers=self.headers)

                if response.status_code == 200:
                    soup = BeautifulSoup(response.text, 'lxml')
                    wiersze = soup.find_all('tr', class_='listblock')

                    opis_tag = soup.find('p', class_='description')
                    opis_tekst = opis_tag.get_text(strip=True) if opis_tag else "Brak opisu"

                    detale = {}
                    for wiersz in wiersze:
                        etykieta_tag = wiersz.find('td', class_='light')
                        wartosc_tag = wiersz.find('td', class_='gray')

                        if etykieta_tag and wartosc_tag:
                            etykieta = etykieta_tag.get_text(strip=True)
                            wartosc = wartosc_tag.get_text(strip=True)
                            detale[etykieta] = wartosc

                    # Dodawanie danych do słownika
                    dane_nieruchomosci.append({
                        'URL': url,
                        'Cena': detale.get('Cena', 'Brak'),
                        'Rodzaj': detale.get('Rodzaj', 'Brak'),
                        'Rok budowy': detale.get('Rok budowy', 'Brak'),
                        'Powierzchnia': detale.get('Powierzchnia', 'Brak'),
                        'Powierzchnia działki': detale.get('Powierzchnia działki', 'Brak'),
                        'Cała powierzchnia': detale.get('Cała powierzchnia', 'Brak'),
                        'Pozostałe miejsca wewnątrz': detale.get('Pozostałe miejsca wewnątrz', 'Brak'),
                        'Ilość pokoi': detale.get('Ilość pokoi', 'Brak'),
                        'Ilość łazienek': detale.get('Ilość łazienek', 'Brak'),
                        'Ilość pięter': detale.get('Ilość pięter', 'Brak'),
                        'Lokalizacja': detale.get('Lokalizacja', 'Brak'),
                        'Ogród': detale.get('Ogród', 'Brak'),
                        'Magazyn na zewnątrz': detale.get('Magazyn na zewnątrz', 'Brak'),
                        'Ogrzewania': detale.get('Ogrzewania', 'Brak'),
                        'Izolacja': detale.get('Izolacja', 'Brak'),
                        'Opis': opis_tekst
                    })

                    print(f"Pobrano {index + 1}/100: Cena: {detale.get('Cena', 'N/A')}")

                time.sleep(1)

                # zapis co 100 ogłoszen
                if (index + 1) % 100 == 0:
                    pd.DataFrame(dane_nieruchomosci).to_excel('wyniki_czesciowe.xlsx', index=False)

            except Exception as e:
                print(f"Błąd przy linku {url}: {e}")
                time.sleep(30)
                continue

        df = pd.DataFrame(dane_nieruchomosci)
        df.to_excel('baza_final.xlsx', index=False)



if __name__ == "__main__":
    scraper = ScraperDomek()

    scraper.wykonaj_test_polaczenia()
    scraper.przygotuj_liste_stron()

    # scraper.pobierz_pliki_html()

    scraper.wyciagnij_linki_ogloszen()
    scraper.tworz_baze_final()