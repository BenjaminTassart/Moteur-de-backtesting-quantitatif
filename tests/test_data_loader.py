import pandas as pd
import yfinance as yf
import os
from src.data_loader import mettre_a_jour_donnees

# Test 1 : charger les données
def test_load_normal(tmp_path, monkeypatch):
    def faux_loader(ticker, start, auto_adjust):
        faux_df = pd.DataFrame({"Close":[100,110]}, index=pd.to_datetime(["2026-01-01","2026-01-02"]))
        return faux_df
    monkeypatch.setattr(yf,"download",faux_loader)

    monkeypatch.chdir(tmp_path)
    mettre_a_jour_donnees(["AAPL"])
    assert(tmp_path/"data"/ "AAPL.parquet").exists()
    data_simule = pd.read_parquet(tmp_path/"data"/ "AAPL.parquet")
    pd.testing.assert_frame_equal(data_simule,faux_loader("AAPL","date",True))
    
# Test 2 : les donnees sont deja la et besoin de reecriture
def test_load_reecriture(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    def faux_loader(ticker, start, auto_adjust):
        faux_df = pd.DataFrame({"Close":[120,130]}, index=pd.to_datetime(["2026-01-03","2026-01-04"]))
        return faux_df
    monkeypatch.setattr(yf,"download",faux_loader)

    os.mkdir("data")
    faux_parquet = pd.DataFrame({"Close":[100,110]},index=pd.to_datetime(["2026-01-01","2026-01-02"]))
    faux_parquet.to_parquet(tmp_path/"data"/"AAPL.parquet")

    mettre_a_jour_donnees(["AAPL"])
    assert(tmp_path/"data"/ "AAPL.parquet").exists()
    data_final = pd.DataFrame({"Close":[100,110,120,130]},index=pd.to_datetime(["2026-01-01","2026-01-02","2026-01-03","2026-01-04"]))
    data_cree = pd.read_parquet(tmp_path/"data"/"AAPL.parquet")
    pd.testing.assert_frame_equal(data_final,data_cree)

# Test 3 : lancer 2 fois la fonction de suite
def test_load_2fois(tmp_path, monkeypatch):
    date_appel = []
    def faux_loader(ticker, start, auto_adjust):
        faux_df = pd.DataFrame({"Close":[100,110]}, index=pd.to_datetime(["2026-01-01","2026-01-02"]))
        date_appel.append(start)
        return faux_df
    monkeypatch.setattr(yf,"download",faux_loader)

    monkeypatch.chdir(tmp_path)
    mettre_a_jour_donnees(["AAPL"])
    mettre_a_jour_donnees(["AAPL"])

    data_simule = pd.read_parquet(tmp_path/"data"/ "AAPL.parquet")
    data_attendu = pd.DataFrame({"Close":[100,110]}, index=pd.to_datetime(["2026-01-01","2026-01-02"]))
    
    pd.testing.assert_frame_equal(data_simule,data_attendu)
    assert((len(date_appel)==2) and (date_appel[1]==pd.Timestamp("2026-01-03")))

