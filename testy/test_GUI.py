"""
Opis modułu: test tworzenia GUI

Autor: Anna Paluchowska
Licencja: MIT
"""
__author__ = "Anna Paluchowska"
__license__ = "MIT"



import pytest
import numpy as np

from GUI import wylicz_cene_z_modelu


class UdawanyModel:
    def __init__(self):
        self.odebrane_dane = None

    def predict(self, df):
        self.odebrane_dane = df
        # Udawany model zawsze zwraca logarytm z 300 000
        return [np.log(300000)]


DANE_UI = {
    "rok_budowy": "2015",
    "powierzchnia": 120,
    "sypialnie": "3",
    "lazienki": "2",
    "toalety": "2",
    "pietra": "2",
    "poddasze": True,
    "lokalizacja": "Centrum",
    "las": False,
    "woda": False,
    "spokojna": True,
    "ogrod": True,
    "garaz": True,
    "izolacja": "Średnia",
    "typ": "Wolnostojący",
}



def test_wylicz_cene_z_poprawnymi_danymi():
    """Sprawdza, czy funkcja poprawnie oblicza cenę bazując na wyniku z modelu."""
    moj_model = UdawanyModel()

    wynik = wylicz_cene_z_modelu(moj_model, DANE_UI)

    # Sprawdzam, czy funkcja poprawnie odwróciła logarytm i zwróciła 300 000
    assert abs(wynik - 300000) < 0.01


def test_wylicz_cene_brak_modelu():
    """Sprawdza, czy wyrzuca błąd, gdy przekażemy None zamiast modelu."""
    with pytest.raises(ValueError, match="Brak modelu"):
        wylicz_cene_z_modelu(None, DANE_UI)


def test_mapowanie_kategorii():
    """Sprawdza, czy funkcja prawidłowo zamienia tekst z interfejsu na jedynki i zera."""
    moj_model = UdawanyModel()

    wylicz_cene_z_modelu(moj_model, DANE_UI)

    df_przekazany = moj_model.odebrane_dane

    assert df_przekazany['Poziom_izolacji_Średnia izolacja'].iloc[0] == 1
    assert df_przekazany['Poziom_izolacji_Pełna izolacja'].iloc[0] == 0

    assert df_przekazany['Centrum'].iloc[0] == 1
    assert df_przekazany['Wieś'].iloc[0] == 0