"""
Opis modułu: Finalne czyszczenie danych i model regresji liniowej

Autor: Anna Paluchowska
Licencja: MIT
"""
__author__ = "Anna Paluchowska"
__license__ = "MIT"


import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score
import statsmodels.api as sm
from statsmodels.stats.outliers_influence import variance_inflation_factor


df= pd.read_excel("baza_do_regresji.xlsx")

### W bazie jest ponad 4000 obs gdzie pwierzchnia jest > powierzhcni calkowitej dlatego usuwam kolumne powierzchncia calkowita
# anomalia_powierzchni = df['Powierzchnia'] > df['Cała powierzchnia']
# liczba_anomalii = anomalia_powierzchni.sum()
#
df = df.drop(columns=[
    "Opis",
    "Pozostałe miejsca wewnątrz",
    "Czy_dodatkowe_miejsce",
    "URL",
    "URL_zdjecia",
    "Cała powierzchnia",
    "Powierzchnia działki"
])


## OUTLIERY ###
print(f"Liczba wierszy przed usunięciem outlierów: {len(df)}")

# Dla ceny
Q1_cena = df['Cena'].quantile(0.25)
Q3_cena = df['Cena'].quantile(0.75)
IQR_cena = Q3_cena - Q1_cena
lower_cena = Q1_cena - 1.5 * IQR_cena
upper_cena = Q3_cena + 1.5 * IQR_cena

# Dla Powierzchni
Q1_pow = df['Powierzchnia'].quantile(0.25)
Q3_pow = df['Powierzchnia'].quantile(0.75)
IQR_pow = Q3_pow - Q1_pow
lower_pow = Q1_pow - 3 * IQR_pow
upper_pow = Q3_pow + 3 * IQR_pow


outlier_cena = (df['Cena'] < lower_cena) | (df['Cena'] > upper_cena)
outlier_pow = (df['Powierzchnia'] < lower_pow) | (df['Powierzchnia'] > upper_pow)

# Rok budowy
outlier_rok = (df['Rok budowy'] < 1500) | (df['Rok budowy'] > 2026)

#pokoje
outlier_pokoje = df['Liczba_pokoi'] > 15
outlier_sypialnie = df['Liczba_sypialni'] > 10
outlier_lazienki = df['Liczba_lazienek'] > 5
outlier_toalety = df['Liczba_toalet'] > 5
outlier_pietra = df['Liczba_pieter'] > 5

### FAKTYCZNE USUNIĘCIE Z BAZY ###
maska_outlierow = (
    outlier_cena | outlier_pow | outlier_rok |
    outlier_pokoje | outlier_sypialnie | outlier_lazienki |
    outlier_toalety | outlier_pietra
)

df = df[~maska_outlierow].reset_index(drop=True)
print(f"Liczba wierszy po usunięciu outlierów: {len(df)}")

df.to_excel("baza_do_regresji_ostateczna.xlsx", index=False)


df_modelowy = df.copy()
print(df_modelowy.head())
# usuwam po kategorii, aby nie tworzyć korelacji
df_modelowy = df_modelowy.drop(columns=[
    'Rodzaj_PL_Dom jednorodzinny (ogólny)',
    'Rodzaj_PL_Willa'
    # Usuwamy bazowy rodzaj domu
], errors="ignore")


# 1. Przygotowanie zmiennych
y = np.log(df_modelowy['Cena'])
X = df_modelowy.drop(columns=['Cena'])

# 2. Podział na zbiór treningowy (80%) i testowy (20%)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 3. Trenowanie modelu
model = LinearRegression()
model.fit(X_train, y_train)

# 4. Sprawdzenie wyników
y_pred = model.predict(X_test)


# 6. Sprawdzenie, co najbardziej wpływa na cenę
wagi = pd.DataFrame({'Cecha': X.columns, 'Waga': model.coef_})
print("\nNajważniejsze cechy domu:")
print(wagi.sort_values(by='Waga', ascending=False).head(10))


X2 = sm.add_constant(X)

model_stats = sm.OLS(y, X2).fit()
print(model_stats.summary())

X_vif = sm.add_constant(X)

vif = pd.DataFrame()
vif["feature"] = X_vif.columns
vif["VIF"] = [variance_inflation_factor(X_vif.values, i)
              for i in range(X_vif.shape[1])]

print(vif.sort_values("VIF", ascending=False))