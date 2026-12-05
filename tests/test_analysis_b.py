import math
import pandas as pd

from src.analysis import maks_hr, srednie_hr


def test_typowe_wartosci_hr():
    df = pd.DataFrame({
        "czas (s)": [0, 1, 2],
        "HR (bpm)": [60, 90, 120],
    })

    srednia = srednie_hr(df)
    maksimum = maks_hr(df)

    assert srednia == 90
    assert maksimum == 120


def test_pusta_ramka_z_poprawnymi_kolumnami():
    df = pd.DataFrame({
        "czas (s)": pd.Series(dtype="float64"),
        "HR (bpm)": pd.Series(dtype="float64"),
    })

    srednia = srednie_hr(df)
    maksimum = maks_hr(df)

    assert math.isnan(srednia)
    assert math.isnan(maksimum)


def test_kolumna_hr_z_samymi_brakami():
    df = pd.DataFrame({
        "czas (s)": [0, 1, 2],
        "HR (bpm)": [float("nan"), float("nan"), float("nan")],
    })

    srednia = srednie_hr(df)
    maksimum = maks_hr(df)

    assert math.isnan(srednia)
    assert math.isnan(maksimum)