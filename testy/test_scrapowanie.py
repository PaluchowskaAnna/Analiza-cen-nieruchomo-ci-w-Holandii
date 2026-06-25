"""
Opis modułu: test Scrapowania danych

Autor: Anna Paluchowska
Licencja: MIT
"""
__author__ = "Anna Paluchowska"
__license__ = "MIT"


import os
import pytest

from scrapowanie_klasy import ScraperDomek


def test_czy_scraper_tworzy_plik_excel():
    """
        Testuje, czy scraper poprawnie tworzy plik Excel z danymi.

        Test wykonuje następujące kroki:
        1. Tworzy tymczasowy plik z linkami.
        2. Inicjalizuje obiekt klasy ScraperDomek.
        3. Wywołuje metodę tworzącą bazę danych.
        4. Sprawdza czy plik 'baza_final.xlsx' istnieje w systemie.
        5. Sprząta po sobie usuwając tymczasowe pliki.

        Raises:
            AssertionError: Jeśli plik 'baza_final.xlsx' nie zostanie utworzony.
        """
    with open("wszystkie_linki_ogloszen.txt", "w", encoding="utf-8") as f:
        f.write("https://szukaj.domek.nl/\n")

    moj_scraper = ScraperDomek()
    moj_scraper.tworz_baze_final()

    assert os.path.exists("baza_final.xlsx") == True

    os.remove("wszystkie_linki_ogloszen.txt")
    if os.path.exists("baza_final.xlsx"):
        os.remove("baza_final.xlsx")

