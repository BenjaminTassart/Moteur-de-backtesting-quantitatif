
# Import
import os
import yfinance as yf
import pandas as pd
from datetime import date, timedelta

def mettre_a_jour_donnees(tickers : list[str])->None:
    
    # Constante 
    date_aujourdhui = date.today()
    date5ans = date_aujourdhui - timedelta(365*5)

    # Ticker utilisé
    os.makedirs("data", exist_ok=True)
    for ticker in tickers:
        chemin = f"data/{ticker}.parquet"
        if os.path.exists(chemin):
            derniere_date = pd.read_parquet(chemin)
            if derniere_date.index.max().date() != date_aujourdhui :
                new_data = yf.download(ticker, start=derniere_date.index.max() + timedelta(1), auto_adjust=True)
                if not new_data.empty:
                    if isinstance(new_data.columns, pd.MultiIndex):
                        new_data.columns = new_data.columns.get_level_values(0)
                    fusion_date = pd.concat([derniere_date,new_data])
                    fusion_date = fusion_date[~fusion_date.index.duplicated(keep="last")].sort_index()
                    fusion_date.to_parquet(chemin)  
        else:
            cible = yf.download(ticker, start=date5ans, auto_adjust=True)
            if isinstance(cible.columns, pd.MultiIndex):
                cible.columns = cible.columns.get_level_values(0)
            if not cible.empty:
                cible.to_parquet(chemin)