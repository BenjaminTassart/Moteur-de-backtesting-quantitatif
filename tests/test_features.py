from src.features import rendement_1J, rendement_30J, rendement_5J, z_score_glissant,ecart_type_glissant
import src.data_loader
import pandas as pd
import pytest as pt
import os


def test_rendement1J(tmp_path,monkeypatch):

    def fausse_mise_a_jour(ticker):
        fausse_data = pd.DataFrame({"Close":[120,110]},index=pd.to_datetime(["2026-01-01","2026-01-02"]))
        os.makedirs("data",exist_ok=True)
        fausse_data.to_parquet(tmp_path/"data"/"AAPL.parquet")
    monkeypatch.setattr(src.data_loader,"mettre_a_jour_donnees",fausse_mise_a_jour)
    monkeypatch.chdir(tmp_path)

    rendement = rendement_1J("AAPL")
    assert(rendement["rendement 1j"].iloc[1] == (110/120 - 1))

def test_rendement5J(tmp_path,monkeypatch):

    def fausse_mise_a_jour(ticker):
        fausse_data = pd.DataFrame({"Close": list(range(100, 106))},index=pd.bdate_range("2026-01-05", periods=6),)
        os.makedirs("data",exist_ok=True)
        fausse_data.to_parquet(tmp_path/"data"/"AAPL.parquet")
    monkeypatch.setattr(src.data_loader,"mettre_a_jour_donnees",fausse_mise_a_jour)
    monkeypatch.chdir(tmp_path)

    rendement = rendement_5J("AAPL")
    assert(rendement["rendement 5j"].iloc[5] == pt.approx(0.05))

def test_rendement30J(tmp_path,monkeypatch):

    def fausse_mise_a_jour(ticker):
        fausse_data = pd.DataFrame({"Close": list(range(100, 131))},index=pd.bdate_range("2026-01-05", periods=31),)
        os.makedirs("data",exist_ok=True)
        fausse_data.to_parquet(tmp_path/"data"/"AAPL.parquet")
    monkeypatch.setattr(src.data_loader,"mettre_a_jour_donnees",fausse_mise_a_jour)
    monkeypatch.chdir(tmp_path)

    rendement = rendement_30J("AAPL")
    assert(rendement["rendement 30j"].iloc[30] == pt.approx(0.3))

def test_ecart_type_glissant(tmp_path,monkeypatch):
    def fausse_mise_a_jour(ticker):
        fausse_data = pd.DataFrame({"Close": [100] * 20 + [125]},index=pd.bdate_range("2026-01-05", periods=21),)
        os.makedirs("data",exist_ok=True)
        fausse_data.to_parquet(tmp_path/"data"/"AAPL.parquet")

    monkeypatch.setattr(src.data_loader,"mettre_a_jour_donnees", fausse_mise_a_jour)
    monkeypatch.chdir(tmp_path)

    ecart_type = ecart_type_glissant("AAPL")
    print(ecart_type)
    assert(ecart_type.iloc[-1]==pt.approx(0.0559017))



def test_z_score_glissant(tmp_path,monkeypatch):
    def fausse_mise_a_jour(ticker):
        fausse_data = pd.DataFrame({"Close": [100] * 20 + [125]},index=pd.bdate_range("2026-01-05", periods=21),)
        os.makedirs("data",exist_ok=True)
        fausse_data.to_parquet(tmp_path/"data"/"AAPL.parquet")

    monkeypatch.setattr(src.data_loader,"mettre_a_jour_donnees", fausse_mise_a_jour)
    monkeypatch.chdir(tmp_path)

    z_score = z_score_glissant("AAPL")
    print(z_score)
    assert(z_score.iloc[-1]==pt.approx(4.2485292))