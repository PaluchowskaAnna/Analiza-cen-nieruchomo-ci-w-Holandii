"""
Opis modułu: Tworzenie GUI

Autor: Anna Paluchowska
Licencja: MIT
"""
__author__ = "Anna Paluchowska"
__license__ = "MIT"


import pandas as pd
import numpy as np
import joblib
from sklearn.linear_model import LinearRegression
import flet as ft
from datetime import datetime


# # 1. Wczytanie danych
# df = pd.read_excel("baza_do_regresji_ostateczna.xlsx")
# df = df.iloc[:, 2:]
#
# # 2. Usuwamy to co usunęłaś w poprzednim modelu
# df = df.drop(columns=['Rodzaj_PL_Dom jednorodzinny (ogólny)', 'Rodzaj_PL_Willa'])
#
# # 3. Definicja zmiennych (zgodnie z analizą istotności)
# # Usuwamy: Liczba_pokoi, Czy_piwnica, Głośna okolica, Rodzaj_PL_Bungalow, Rodzaj_PL_Kamienica / Rezydencja
# zmienne_do_modelu = [
#     'Rok budowy', 'Powierzchnia', 'Liczba_sypialni', 'Liczba_lazienek',
#     'Liczba_toalet', 'Liczba_pieter', 'Czy_poddasze', 'Osiedle', 'Centrum',
#     'Wieś', 'Przy lesie', 'Przy wodzie', 'Spokojna okolica', 'Czy_ogrod',
#     'Czy_garaz', 'Poziom_izolacji_Pełna izolacja', 'Poziom_izolacji_Średnia izolacja',
#     'Rodzaj_PL_Dom szeregowy', 'Rodzaj_PL_Dom szeregowy skrajny',
#     'Rodzaj_PL_Dom szeregowy łączony', 'Rodzaj_PL_Dom wolnostojący'
# ]
#
# y = np.log(df['Cena'])
# X = df[zmienne_do_modelu]
#
# # 4. Trenowanie
# model_finalny = LinearRegression()
# model_finalny.fit(X, y)
#
# # 5. Zapisanie modelu
# joblib.dump(model_finalny, 'model_wyceny.pkl')

model = joblib.load('model_wyceny.pkl')

from datetime import datetime
import flet as ft
import joblib
import numpy as np
import pandas as pd

try:
    model = joblib.load("model_wyceny.pkl")
except Exception:
    model = None

MODEL_COLUMNS = [
    "Rok budowy",
    "Powierzchnia",
    "Liczba_sypialni",
    "Liczba_lazienek",
    "Liczba_toalet",
    "Liczba_pieter",
    "Czy_poddasze",
    "Osiedle",
    "Centrum",
    "Wieś",
    "Przy lesie",
    "Przy wodzie",
    "Spokojna okolica",
    "Czy_ogrod",
    "Czy_garaz",
    "Poziom_izolacji_Pełna izolacja",
    "Poziom_izolacji_Średnia izolacja",
    "Rodzaj_PL_Dom szeregowy",
    "Rodzaj_PL_Dom szeregowy skrajny",
    "Rodzaj_PL_Dom szeregowy łączony",
    "Rodzaj_PL_Dom wolnostojący",
]

def wylicz_cene_z_modelu(model, dane_ui):
    """
    Czysta funkcja przyjmująca model i słownik z danymi z UI.
    Zwraca wyliczoną cenę w EUR lub wyrzuca błąd.
    """
    if model is None:
        raise ValueError("Brak modelu. Nie można wyliczyć ceny.")

    dane = {
        "Rok budowy": float(dane_ui["rok_budowy"]),
        "Powierzchnia": float(dane_ui["powierzchnia"]),
        "Liczba_sypialni": int(dane_ui["sypialnie"]),
        "Liczba_lazienek": int(dane_ui["lazienki"]),
        "Liczba_toalet": int(dane_ui["toalety"]),
        "Liczba_pieter": int(dane_ui["pietra"]),
        "Czy_poddasze": int(bool(dane_ui["poddasze"])),
        "Osiedle": 1 if dane_ui["lokalizacja"] == "Osiedle" else 0,
        "Centrum": 1 if dane_ui["lokalizacja"] == "Centrum" else 0,
        "Wieś": 1 if dane_ui["lokalizacja"] == "Wieś" else 0,
        "Przy lesie": int(bool(dane_ui["las"])),
        "Przy wodzie": int(bool(dane_ui["woda"])),
        "Spokojna okolica": int(bool(dane_ui["spokojna"])),
        "Czy_ogrod": int(bool(dane_ui["ogrod"])),
        "Czy_garaz": int(bool(dane_ui["garaz"])),
        "Poziom_izolacji_Pełna izolacja": 1 if dane_ui["izolacja"] == "Wysoka" else 0,
        "Poziom_izolacji_Średnia izolacja": 1 if dane_ui["izolacja"] == "Średnia" else 0,
        "Rodzaj_PL_Dom szeregowy": 1 if dane_ui["typ"] == "Szeregowy" else 0,
        "Rodzaj_PL_Dom szeregowy skrajny": 1 if dane_ui["typ"] == "Szeregowy skrajny" else 0,
        "Rodzaj_PL_Dom szeregowy łączony": 1 if dane_ui["typ"] == "Szeregowy łączony" else 0,
        "Rodzaj_PL_Dom wolnostojący": 1 if dane_ui["typ"] == "Wolnostojący" else 0,
    }

    df_input = pd.DataFrame([dane])
    df_input = df_input[MODEL_COLUMNS]

    log_price = model.predict(df_input)[0]
    return np.exp(log_price)

def main(page: ft.Page):
    page.title = "Kalkulator wyceny nieruchomości"
    page.padding = 24
    page.window_width = 980
    page.window_height = 780
    page.scroll = "auto"
    page.bgcolor = "#f5f7fb"

    def sekcja(tytul, elementy):
        return ft.Container(
            bgcolor="white",
            border_radius=8,
            padding=20,
            expand=True,
            content=ft.Column(
                [
                    ft.Row(
                        [ft.Text(tytul, size=22, weight="bold", text_align="center")],
                        alignment="center",
                    ),
                    ft.Divider(),
                ] + elementy,
                spacing=12,
            ),
        )

    def licznik(nazwa, maksimum):
        wartosc = ft.Text("-", size=18, width=30, text_align="center")

        def minus(e):
            if wartosc.value == "-":
                return

            if int(wartosc.value) > 0:
                wartosc.value = str(int(wartosc.value) - 1)
                page.update()

        def plus(e):
            if wartosc.value == "-":
                wartosc.value = "1"
            elif int(wartosc.value) < maksimum:
                wartosc.value = str(int(wartosc.value) + 1)

            page.update()

        kontrolka = ft.Row(
            [
                ft.Text(nazwa, weight="bold", expand=True),
                ft.TextButton("-", on_click=minus),
                wartosc,
                ft.TextButton("+", on_click=plus),
            ],
            alignment="spaceBetween",
        )

        return kontrolka, wartosc

    typ = ft.Dropdown(
        label="Typ domu",
        value="Wolnostojący",
        options=[
            ft.dropdown.Option("Wolnostojący"),
            ft.dropdown.Option("Szeregowy"),
            ft.dropdown.Option("Szeregowy łączony"),
            ft.dropdown.Option("Szeregowy skrajny"),
        ],
    )

    lokalizacja = ft.Dropdown(
        label="Lokalizacja",
        value="Centrum",
        options=[
            ft.dropdown.Option("Centrum"),
            ft.dropdown.Option("Wieś"),
            ft.dropdown.Option("Osiedle"),
        ],
    )

    rok_budowy = ft.TextField(label="Rok budowy", read_only=True)

    def ustaw_rok(e):
        if kalendarz.value:
            rok_budowy.value = str(kalendarz.value.year)
            page.update()

    kalendarz = ft.DatePicker(
        first_date=datetime(1800, 1, 1),
        last_date=datetime(2026, 12, 31),
        on_change=ustaw_rok,
    )

    def otworz_kalendarz(e):
        if kalendarz not in page.overlay:
            page.overlay.append(kalendarz)
        kalendarz.open = True
        page.update()

    rok_budowy.on_focus = otworz_kalendarz
    rok_budowy.on_click = otworz_kalendarz

    powierzchnia_tekst = ft.Text("100 m²", weight="bold", color="#2f6690")

    def zmien_powierzchnie(e):
        powierzchnia_tekst.value = str(int(powierzchnia.value)) + " m²"
        page.update()

    powierzchnia = ft.Slider(
        min=20,
        max=500,
        divisions=480,
        value=100,
        label="{value} m²",
        on_change=zmien_powierzchnie,
    )

    sypialnie_ui, sypialnie = licznik("Sypialnie", 15)
    lazienki_ui, lazienki = licznik("Łazienki", 10)
    toalety_ui, toalety = licznik("Toalety", 10)
    pietra_ui, pietra = licznik("Piętra", 4)

    izolacja = ft.Dropdown(
        label="Poziom izolacji",
        value="Średnia",
        options=[
            ft.dropdown.Option("Niska"),
            ft.dropdown.Option("Średnia"),
            ft.dropdown.Option("Wysoka"),
        ],
    )

    poddasze = ft.Checkbox(label="Poddasze")
    ogrod = ft.Checkbox(label="Ogród")
    garaz = ft.Checkbox(label="Garaż")
    las = ft.Checkbox(label="Przy lesie")
    woda = ft.Checkbox(label="Przy wodzie")
    spokojna = ft.Checkbox(label="Spokojna okolica")

    wynik = ft.Text(size=24, weight="bold", color="#1f2937")

    def oblicz(e):
        if sypialnie.value == "-" or lazienki.value == "-" or toalety.value == "-" or pietra.value == "-":
            wynik.value = "Uzupełnij liczbę sypialni, łazienek, toalet i pięter."
            page.update()
            return

        try:
            dane_ui = {
                "rok_budowy": rok_budowy.value,
                "powierzchnia": powierzchnia.value,
                "sypialnie": sypialnie.value,
                "lazienki": lazienki.value,
                "toalety": toalety.value,
                "pietra": pietra.value,
                "poddasze": poddasze.value,
                "lokalizacja": lokalizacja.value,
                "las": las.value,
                "woda": woda.value,
                "spokojna": spokojna.value,
                "ogrod": ogrod.value,
                "garaz": garaz.value,
                "izolacja": izolacja.value,
                "typ": typ.value,
            }
            price = wylicz_cene_z_modelu(model, dane_ui)
            wynik.value = "Szacowana cena: {:,.2f} EUR".format(price)

        except Exception as err:
            wynik.value = "Błąd: " + str(err)

        page.update()
    podstawowe = sekcja(
        "Podstawowe informacje",
        [
            typ,
            lokalizacja,
            rok_budowy,
            ft.Row(
                [
                    ft.Text("Powierzchnia", weight="bold", expand=True),
                    powierzchnia_tekst,
                ]
            ),
            powierzchnia,
        ],
    )

    pokoje = sekcja(
        "Pokoje",
        [
            sypialnie_ui,
            lazienki_ui,
            toalety_ui,
            pietra_ui,
        ],
    )

    dodatkowe = sekcja(
        "Dodatkowe cechy",
        [
            izolacja,
            poddasze,
            ogrod,
            garaz,
            las,
            woda,
            spokojna,
        ],
    )

    naglowek = ft.Column(
        [
            ft.Text(
                "Kalkulator wyceny nieruchomości w Holandii",
                size=40,
                weight="bold",
                color="#1f2937",
                text_align="center",
            ),
            ft.Text(
                "Uzupełnij parametry nieruchomości i oblicz jej orientacyjną wartość.",
                size=16,
                color="#667085",
                text_align="center",
            ),
        ],
        horizontal_alignment="center",
    )


    page.add(
        ft.Column(
            [
                naglowek,
                ft.Row(
                    [podstawowe, pokoje, dodatkowe],
                    spacing=18,
                    vertical_alignment="start",
                ),
                ft.Row(
                    [
                        ft.ElevatedButton(
                            "Oblicz cenę",
                            on_click=oblicz,
                            width=180,
                            height=54,
                        ),
                        wynik,
                    ],
                    spacing=18,
                    vertical_alignment="center",
                ),
            ],
            spacing=18,
            horizontal_alignment="center",
        )
    )


if __name__ == "__main__":
    ft.app(target=main)