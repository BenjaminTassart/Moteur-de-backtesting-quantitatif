
# Import
import os
import yfinance as yf
import pandas as pd
from datetime import date, timedelta

def mettre_a_jour_donnees(tickers : list[str])->None:
    
    # Constante 
    date_aujourdhui = date.today()
    date_debut_historique = date_aujourdhui - timedelta(365*5)

    # Ticker utilisé
    os.makedirs("data", exist_ok=True)
    for ticker in tickers:
        chemin_parquet = f"data/{ticker}.parquet"
        if os.path.exists(chemin_parquet):
            historique_existant = pd.read_parquet(chemin_parquet)
            if historique_existant.index.max().date() != date_aujourdhui :
                nouveaux_cours = yf.download(ticker, start=historique_existant.index.max() + timedelta(1), auto_adjust=True)
                if not nouveaux_cours.empty:
                    if isinstance(nouveaux_cours.columns, pd.MultiIndex):
                        nouveaux_cours.columns = nouveaux_cours.columns.get_level_values(0)
                    historique_actualise = pd.concat([historique_existant,nouveaux_cours])
                    historique_actualise = historique_actualise[~historique_actualise.index.duplicated(keep="last")].sort_index()
                    historique_actualise.to_parquet(chemin_parquet)  
        else:
            historique_initial = yf.download(ticker, start=date_debut_historique, auto_adjust=True)
            if isinstance(historique_initial.columns, pd.MultiIndex):
                historique_initial.columns = historique_initial.columns.get_level_values(0)
            if not historique_initial.empty:
                historique_initial.to_parquet(chemin_parquet)