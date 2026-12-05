"""
Wczytywanie danych i wizualizacja - OSOBA A.

Zadanie: zaimplementowac ponizsze funkcje przy pomocy agenta AI.
Nie zmieniaj nazw funkcji ani kolejnosci argumentow - main.py
zaklada dokladnie taki interfejs.
"""

import pandas as pd
import matplotlib

matplotlib.use("Agg")  # zapis do pliku bez okna graficznego
import matplotlib.pyplot as plt  # noqa: E402


def wczytaj_dane(sciezka):
    """Wczytuje dane z pliku CSV i zwraca ramke danych (pandas.DataFrame).

    Plik ma dwie kolumny: 'czas (s)' oraz 'HR (bpm)'.

    Args:
        sciezka (str): sciezka do pliku CSV.

    Returns:
        pandas.DataFrame: wczytane dane.
    """
    df = pd.read_csv(sciezka)
    df = df.dropna(subset=["czas (s)", "HR (bpm)"])
    df = df[df["HR (bpm)"].between(30, 220)]
    return df.drop_duplicates(subset=["czas (s)"], keep="first")


def rysuj_wykres(df, plik_wyjsciowy):
    """Rysuje przebieg HR w czasie i zapisuje wykres do pliku PNG.

    Wykres powinien miec opisane osie oraz tytul.

    Args:
        df (pandas.DataFrame): dane zwrocone przez wczytaj_dane().
        plik_wyjsciowy (str): nazwa pliku PNG do zapisania.

    Returns:
        str: sciezka zapisanego pliku (ta sama, co plik_wyjsciowy).
    """
    figura, os = plt.subplots()
    try:
        os.plot(df["czas (s)"], df["HR (bpm)"])
        os.set_title("HR w czasie")
        os.set_xlabel("czas (s)")
        os.set_ylabel("HR (bpm)")
        os.grid(True)
        figura.savefig(plik_wyjsciowy)
    finally:
        plt.close(figura)

    return plik_wyjsciowy
