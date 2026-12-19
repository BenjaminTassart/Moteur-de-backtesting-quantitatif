import pandas as pd
import yfinance as yf
import os
from src.data_loader import mettre_a_jour_donnees

# Test 1 : charger les données
def test_chargement_initial(tmp_path, monkeypatch):
    def simuler_telechargement(ticker, start, auto_adjust):
        cours_simules = pd.DataFrame({"Close":[100,110]}, index=pd.to_datetime(["2026-01-01","2026-01-02"]))
        return cours_simules
    monkeypatch.setattr(yf,"download",simuler_telechargement)

    monkeypatch.chdir(tmp_path)
    mettre_a_jour_donnees(["AAPL"])
    assert(tmp_path/"data"/ "AAPL.parquet").exists()
    cours_enregistres = pd.read_parquet(tmp_path/"data"/ "AAPL.parquet")
    pd.testing.assert_frame_equal(cours_enregistres,simuler_telechargement("AAPL","date",True))
    
# Test 2 : les donnees sont deja la et besoin de reecriture
def test_ajout_nouveaux_cours(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    def simuler_telechargement(ticker, start, auto_adjust):
        cours_simules = pd.DataFrame({"Close":[120,130]}, index=pd.to_datetime(["2026-01-03","2026-01-04"]))
        return cours_simules
    monkeypatch.setattr(yf,"download",simuler_telechargement)

    os.mkdir("data")
    historique_initial = pd.DataFrame({"Close":[100,110]},index=pd.to_datetime(["2026-01-01","2026-01-02"]))
    historique_initial.to_parquet(tmp_path/"data"/"AAPL.parquet")

    mettre_a_jour_donnees(["AAPL"])
    assert(tmp_path/"data"/ "AAPL.parquet").exists()
    cours_attendus = pd.DataFrame({"Close":[100,110,120,130]},index=pd.to_datetime(["2026-01-01","2026-01-02","2026-01-03","2026-01-04"]))
    historique_actualise = pd.read_parquet(tmp_path/"data"/"AAPL.parquet")
    pd.testing.assert_frame_equal(cours_attendus,historique_actualise)

# Test 3 : lancer 2 fois la fonction de suite
def test_mise_a_jour_sans_doublons(tmp_path, monkeypatch):
    dates_debut_demandees = []
    def simuler_telechargement(ticker, start, auto_adjust):
        cours_simules = pd.DataFrame({"Close":[100,110]}, index=pd.to_datetime(["2026-01-01","2026-01-02"]))
        dates_debut_demandees.append(start)
        return cours_simules
    monkeypatch.setattr(yf,"download",simuler_telechargement)

    monkeypatch.chdir(tmp_path)
    mettre_a_jour_donnees(["AAPL"])
    mettre_a_jour_donnees(["AAPL"])

    cours_enregistres = pd.read_parquet(tmp_path/"data"/ "AAPL.parquet")
    historique_attendu = pd.DataFrame({"Close":[100,110]}, index=pd.to_datetime(["2026-01-01","2026-01-02"]))
    
    pd.testing.assert_frame_equal(cours_enregistres,historique_attendu)
    assert((len(dates_debut_demandees)==2) and (dates_debut_demandees[1]==pd.Timestamp("2026-01-03")))

