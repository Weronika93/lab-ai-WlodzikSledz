"""
Analiza danych - OSOBA B.

Zadanie: zaimplementowac ponizsze funkcje przy pomocy agenta AI.
Nie zmieniaj nazw funkcji ani kolejnosci argumentow - main.py
zaklada dokladnie taki interfejs.
"""
import pandas as pd

def srednie_hr(df):
    """Zwraca srednia wartosc tetna z kolumny 'HR (bpm)'.

     Args:
        df (pandas.DataFrame): dane zwrocone przez wczytaj_dane().

    Returns:
        float: srednie tetno w bpm.
    """
    # Gdy brak danych lub kolumny, zwracamy nan zamiast zmieniac braki na zero.
    if df is None or df.empty or "HR (bpm)" not in df.columns:
        return float("nan")

    return float(df["HR (bpm)"].mean())



def maks_hr(df):
    """Zwraca maksymalna wartosc tetna z kolumny 'HR (bpm)'.

    Args:
        df (pandas.DataFrame): dane zwrocone przez wczytaj_dane().

    Returns:
        float: maksymalne tetno w bpm.
    """
    # Gdy brak danych lub kolumny, zwracamy nan zamiast zmieniac braki na zero.
    if df is None or df.empty or "HR (bpm)" not in df.columns:
        return float("nan")

    return float(df["HR (bpm)"].max())

   
