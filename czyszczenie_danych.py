"""
Opis modułu: Czyszczenie danych do analizy

Autor: Anna Paluchowska
Licencja: MIT
"""
__author__ = "Anna Paluchowska"
__license__ = "MIT"

import pandas as pd
import re
import numpy as np
from collections import Counter

# df_dane= pd.read_excel("baza_final.xlsx")
# df_zdjecia= pd.read_excel("linki_zdjecia.xlsx")

# ŁĄCZENIE TABEL
# df_wynikowy = pd.merge(
#     df_dane,
#     df_zdjecia,
#     left_on='URL',
#     right_on='URL_ogloszenia',
#     how='left'
# )
#
# df_wynikowy = df_wynikowy.drop(columns=['URL_ogloszenia'])
# df_wynikowy.to_excel("baza_z_linkami_zdjec.xlsx", index=False)


# CZYSZCZENIE CENY
# def czysc_cene(df, kolumna_ceny):
#     df[kolumna_ceny] = df[kolumna_ceny].astype(str)
#     df[kolumna_ceny] = df[kolumna_ceny].str.replace(' €', '', regex=False)
#     df[kolumna_ceny] = df[kolumna_ceny].str.replace('.', '', regex=False)
#     df[kolumna_ceny] = df[kolumna_ceny].replace('Brak', pd.NA)
#
#     df[kolumna_ceny] = pd.to_numeric(df[kolumna_ceny], errors='coerce')
#     return df
#
# df_wynikowy = czysc_cene(df_wynikowy, 'Cena')
#
#
# USUWANIE TEKSTU Z KOLUMN LICZBOWYCH
# def wyciagnij_liczbe(wartosc):
#     wartosc_str = str(wartosc)
#     match = re.search(r'\d+', wartosc_str)
#     return int(match.group()) if match else None
#
# kolumny_do_czyszczenia = ['Rok budowy', 'Powierzchnia', 'Powierzchnia działki', 'Cała powierzchnia', 'Pozostałe miejsca wewnątrz']
#
# for col in kolumny_do_czyszczenia:
#     df_wynikowy[col] = df_wynikowy[col].apply(wyciagnij_liczbe)
#

# SPRAWDZAM JAKIE TYPY ZABUDOWY SĄ NAJCZĘSTSZE
# top_frazy = df_wynikowy['Rodzaj'].value_counts().head(20)
# print(top_frazy)
# wszystkie_slowa = df_wynikowy['Rodzaj'].astype(str).str.lower().str.replace(',', '').str.split(expand=True).stack()
# top_slowa = wszystkie_slowa.value_counts().head(20)
## print(top_slowa)

# df_wynikowy = pd.read_excel("baza_z_linkami_zdjec_przedusunieciemduplikatow.xlsx")

# TŁUMACZĘ I KATEGORYZUJĘ ZABUDOWĘ Z KOLUMNY "Rodzaj"
# def kategoryzuj_zabudowe(tekst):
#     tekst = str(tekst).lower()
#     if 'vrijstaande' in tekst or 'wolnostojący' in tekst:
#         return 'Dom wolnostojący'
#     elif '2-onder-1' in tekst:
#         return 'Bliźniak'
#
#     elif 'tussenwoning' in tekst:
#         return 'Dom szeregowy'
#     elif 'hoekwoning' in tekst or 'eindwoning' in tekst:
#         return 'Dom szeregowy skrajny'
#     elif 'geschakelde' in tekst:
#         return 'Dom szeregowy łączony'
#
#     elif 'villa' in tekst:
#         return 'Willa'
#     elif 'bungalow' in tekst:
#         return 'Bungalow'
#     elif 'woonboerderij' in tekst:
#         return 'Dom wiejski'
#     elif 'herenhuis' in tekst:
#         return 'Kamienica / Rezydencja'
#
#     elif 'brak' in tekst or tekst == 'nan':
#         return 'Brak danych'
#     else:
#         return 'Dom jednorodzinny (ogólny)'
#
# df_wynikowy['Rodzaj_PL'] = df_wynikowy['Rodzaj'].apply(kategoryzuj_zabudowe)
#

# print(df_wynikowy["Rodzaj_PL"].tail(1000))
# print(df_wynikowy[500:600].to_string())


# LICZBA POKOI
# def wyciagnij_dane_nieruchomosci(df):
#      # 1. Pokoje
#     df['Liczba_pokoi'] = df['Ilość pokoi'].str.extract(r'(\d+)').astype(float)
#
#     # 2. Sypialnie
#     df['Liczba_sypialni'] = df['Ilość pokoi'].str.extract(r'\((\d+)').astype(float)
#
#     # 3. Łazienki
#     df['Liczba_lazienek'] = df['Ilość łazienek'].str.extract(r'(\d+)').astype(float)
#
#     # 4. Toalety
#     df['Liczba_toalet'] = df['Ilość łazienek'].str.extract(r'(\d+) apart').astype(float)
#
#     # 5. Piętra i dodatki
#     def check_exists(tekst, wzorzec):
#         tekst = str(tekst).lower()
#         if 'brak' in tekst or tekst == 'nan':
#             return np.nan  # Zwraca puste pole
#         return 1 if re.search(wzorzec, tekst) else 0
#
#     df['Czy_poddasze'] = df['Ilość pięter'].apply(lambda x: check_exists(x, 'zolder|vliering'))
#     df['Czy_piwnica'] = df['Ilość pięter'].apply(lambda x: check_exists(x, 'kelder'))
#
#     return df
# #
# df_wynikowy = wyciagnij_dane_nieruchomosci(df_wynikowy)
# df_wynikowy.to_excel("baza_z_linkami_zdjec.xlsx", index=False)






# NAJCZĘSTSZE SŁOWA W KOLUMNIE "Lokalizacja"
# stop_words = ['en', 'in', 'aan', 'de', 'het', 'op', 'bij', 'met', 'van', 'naar']
# wszystkie_slowa_lok = df_wynikowy['Lokalizacja'].astype(str).str.lower().str.replace(',', '').str.split(expand=True).stack()
# wszystkie_slowa_lok = wszystkie_slowa_lok[~wszystkie_slowa_lok.isin(stop_words)]
#
# top_slowa_lokalizacja = wszystkie_slowa_lok.value_counts().head(20)
# print(top_slowa_lokalizacja)

# print(df_wynikowy.head(50).to_string())


# KATEGORIE DLA LOKALIZACJI DOMU
# def przypisz_cechy_lokalizacji(tekst):
#     tekst = str(tekst).lower()
#     if 'brak' in tekst or tekst == 'nan' or tekst == 'none':
#         # Zwracamy serię wypełnioną np.np.nan dla wszystkich cech
#         return pd.Series({
#             'Osiedle': np.nan, 'Centrum': np.nan, 'Wieś': np.nan,
#             'Przy lesie': np.nan, 'Przy wodzie': np.nan,
#             'Spokojna okolica': np.nan, 'Głośna okolica': np.nan
#         })

#     cechy = {
#         'Osiedle': 1 if 'woonwijk' in tekst else 0,
#         'Centrum': 1 if 'centrum' in tekst else 0,
#         'Wieś': 1 if 'landelijk' in tekst or 'woonboerderij' in tekst else 0,
#         'Przy lesie': 1 if 'bos' in tekst or 'bosrijke' in tekst or 'bosrand' in tekst else 0,
#         'Przy wodzie': 1 if 'water' in tekst or 'vaarwater' in tekst else 0,
#         'Spokojna okolica': 1 if 'rustige' in tekst else 0,
#         'Głośna okolica': 1 if 'drukke' in tekst else 0
#     }
#     return pd.Series(cechy)

# df_wynikowy = df_wynikowy.drop(columns=['Osiedle', 'Centrum', 'Wieś', 'Przy lesie', 'Przy wodzie', 'Spokojna okolica', 'Głośna okolica'], errors='ignore')
#
# df_cechy = df_wynikowy['Lokalizacja'].apply(przypisz_cechy_lokalizacji)
# df_wynikowy = pd.concat([df_wynikowy, df_cechy], axis=1)



# SPRAWDZAM LICZEBNOŚĆ NOWYCH KOLUMN
# kolumny_cech = ['Osiedle', 'Centrum', 'Wieś', 'Przy lesie', 'Przy wodzie', 'Spokojna okolica', 'Głośna okolica']

# # Suma jedynek powie, ile jest ofert w danej kategorii
# print(df_wynikowy[kolumny_cech].sum())
#
# print(df_wynikowy[kolumny_cech + ['Liczba_pokoi', 'Liczba_lazienek', 'Cena']].isnull().sum())


# df_wynikowy.to_excel("baza_z_linkami_zdjec.xlsx", index=False)


# OGRÓD, MAGAZYN NA ZEWNĄTRZ, IZOLACJA
# def kategoryzuj_izolacje(tekst):
#     tekst = str(tekst).lower()
#
#     if 'brak' in tekst or tekst == 'nan':
#         return 'Brak danych'
#     if 'geen isolatie' in tekst:
#         return 'Brak izolacji'
#
#     # Punkty za każdy element
#     punkty = 0
#     if 'dakisolatie' in tekst: punkty += 1
#     if 'muurisolatie' in tekst: punkty += 1
#     if 'vloerisolatie' in tekst: punkty += 1
#     if 'dubbel glas' in tekst or 'hr' in tekst or 'driedubbel' in tekst: punkty += 1
#     if 'volledig gesoleerd' in tekst: punkty += 2  # Dodatkowy bonus za pełne info
#
#     # Kategoryzacja na podstawie punktów
#     if punkty >= 4: return 'Pełna izolacja'
#     if punkty >= 2: return 'Średnia izolacja'
#     if punkty >= 1: return 'Mała izolacja'
#
#     return 'Brak danych'


# Tworzymy nową kolumnę
# df_wynikowy['Poziom_izolacji'] = df_wynikowy['Izolacja'].apply(kategoryzuj_izolacje)
# # print(df_wynikowy[500:600].to_string())
#
# #FUNKCJA DO OGRODU I MAGAZYNU
# def kategoryzuj_z_nan(tekst):
#     tekst = str(tekst).lower()
#
#     if 'brak' in tekst or tekst == 'nan' or tekst == 'none' or tekst == 'null':
#         return np.nan
##     else:
#         return 1

# df_wynikowy = df_wynikowy.drop(columns=['Czy_ogrod', 'Czy_dodatkowe_miejsce'], errors='ignore')

# df_wynikowy['Czy_ogrod'] = df_wynikowy['Ogród'].apply(kategoryzuj_z_nan)
# df_wynikowy['Czy_dodatkowe_miejsce'] = df_wynikowy['Magazyn na zewnątrz'].apply(kategoryzuj_z_nan)

# print(df_wynikowy.head(60).to_string())
# df_wynikowy.to_excel("baza_z_linkami_zdjec.xlsx", index=False)
#
# df_wynikowy= df_wynikowy.drop(["Rodzaj", "Ilość pokoi", "Ilość pięter", "Ilość łazienek", "Lokalizacja", "Ogród", "Magazyn na zewnątrz", "Ogrzewania", "Izolacja"], axis=1 )
# df_wynikowy.to_excel("baza_z_linkami_zdjec.xlsx", index=False)

# Z KOLUMNY OPIS WYCIĄGAM INFORMACJĘ O GARAŻU
# def czy_ma_garaz(tekst):
    # lista_slow_garaz = [
    #     'garage', 'garáž', 'parkeerplaats', 'oprit',
    #     'garagebox', 'carport', 'eigen parkeergelegenheid'
    # ]
    #
    # opis = str(tekst).lower()
    #
    # for slowo in lista_slow_garaz:
    #     if slowo in opis:
    #         return 1
    #
    # # Jeśli opis to "brak" lub "nan", zwracamy NaN
    # if 'brak' in opis or opis == 'nan' or opis == 'none':
    #     return np.nan
    #
    # return 0

# df_wynikowy = df_wynikowy.drop(columns=['Czy_garaz'], errors='ignore')
#
# df_wynikowy['Czy_garaz'] = df_wynikowy['Opis'].apply(czy_ma_garaz)

#  Podsumowanie
# print(df_wynikowy['Czy_garaz'].value_counts(dropna=False))
#

# print(df_wynikowy.head(50).to_string())
# df_wynikowy.to_excel("Baza_bez_inputacji_przed_dropcolumns.xlsx", index=False)

#### USUWANIE KOLUMN I IMPUTACJA
# df_2 = pd.read_excel("Baza_bez_inputacji_przed_dropcolumns.xlsx")
#
# kolumny_do_usuniecia = [
#     'Rodzaj',
#     'Ilość pokoi',
#     'Ilość łazienek',
#     'Ilość pięter',
#     'Lokalizacja',
#     'Ogród',
#     'Magazyn na zewnątrz',
#     'Ogrzewania',
#     'Izolacja'
# ]

# df_model = df_2.drop(columns=kolumny_do_usuniecia, errors='ignore')

# print(df_model.head(100).to_string())


df_model2 = pd.read_excel("Baza_przed_imputacja.xlsx")

#usuwam wiersze, gdzie jest sam opis
df_model2.replace(['Brak danych', 'NaN', 'Brak', r'^\s*$'], np.nan, regex=True, inplace=True)

kolumny_z_danymi = [
    'Cena', 'Rok budowy', 'Powierzchnia', 'Liczba_pokoi',
    'Liczba_sypialni', 'Liczba_toalet', 'Liczba_lazienek',
    'Czy_piwnica','Centrum']

df_czysty = df_model2.dropna(subset=kolumny_z_danymi, how='all')


# print(df_czysty[1000:1050].to_string())

kolumny_krytyczne = [
    'Cena',
    'Powierzchnia',
    'Rodzaj_PL']

df_bez_brakow = df_czysty.dropna(subset=kolumny_krytyczne, how='any')

# # Sprawdzenie wyniku
# print(f"Liczba wierszy przed: {len(df_czysty)}")
# print(f"Liczba wierszy po usunięciu: {len(df_bez_brakow)}")
#


### IMPUTACJA BRAKÓW
# nie biorę w modellu pod uwagę kolumn: dodatkowe miejsca wewnątrz, czy_dodatkowe_miejsce, opis

# imputacja medianą
cols_median = ['Rok budowy', 'Powierzchnia działki', 'Cała powierzchnia',
               'Liczba_sypialni', 'Liczba_lazienek', 'Liczba_toalet']

for col in cols_median:
    df_bez_brakow[col] = df_bez_brakow[col].fillna(df_bez_brakow[col].median())


#imputacja dominantą- lokalizacja
cols_lokalizacja = ['Osiedle', 'Centrum', 'Wieś', 'Przy lesie',
                    'Przy wodzie', 'Spokojna okolica', 'Głośna okolica']

for col in cols_lokalizacja:
    moda = df_bez_brakow[col].mode()[0]
    df_bez_brakow[col] = df_bez_brakow[col].fillna(moda)


#izolacja
df_bez_brakow['Poziom_izolacji'] = df_bez_brakow['Poziom_izolacji'].fillna(df_bez_brakow['Poziom_izolacji'].mode()[0])

# TWORZENIE DUMMY VARIABLES
df = pd.get_dummies(df_bez_brakow, columns=['Poziom_izolacji', 'Rodzaj_PL'], drop_first=True)

# Zamiana True/False na 1/0 dla nowo powstałych kolumn
kolumny_dummy = [col for col in df.columns if col.startswith('Poziom_izolacji_') or col.startswith('Rodzaj_PL_')]
df[kolumny_dummy] = df[kolumny_dummy].astype(int)

# print(df.isnull().sum())
# .iloc bierze wiersze od pozycji 0 do 999
# print(df.head(50).to_string())


# Braki w ogrodzie
df['Czy_ogrod'] = df['Czy_ogrod'].fillna(0)
df['Czy_ogrod'] = df['Czy_ogrod'].astype(int)

df['Czy_garaz'] = df['Czy_garaz'].fillna(0)
df['Czy_garaz'] = df['Czy_garaz'].astype(int)

print(df.tail(1000).to_string())
# print(df.isnull().sum())

df.to_excel("baza_do_regresji.xlsx", index=False)



