import pandas as pd

from src.io_plot import rysuj_wykres, wczytaj_dane


def test_czyszczenie(tmp_path):
    sciezka = tmp_path / "hr.csv"
    sciezka.write_text(
        "czas (s),HR (bpm)\n"
        "0,72\n"
        "1,\n"
        "2,250\n"
        "3,40\n"
        "3,50\n",
        encoding="utf-8",
    )

    df = wczytaj_dane(sciezka)

    assert df["czas (s)"].tolist() == [0, 3]
    assert df["HR (bpm)"].tolist() == [72, 40]


def test_same_bledy(tmp_path):
    sciezka = tmp_path / "bledne_hr.csv"
    sciezka.write_text(
        "czas (s),HR (bpm)\n"
        "0,-5\n"
        "1,0\n",
        encoding="utf-8",
    )

    df = wczytaj_dane(sciezka)

    assert df.empty


def test_wykres(tmp_path):
    df = pd.DataFrame({"czas (s)": [0, 1], "HR (bpm)": [72, 74]})
    plik = tmp_path / "wykres.png"

    rysuj_wykres(df, str(plik))

    assert plik.is_file()
    assert plik.stat().st_size > 0
