from . import data_loader as dl
import pandas as pd

def rendement_1J(ticker):
    dl.mettre_a_jour_donnees(ticker)
    chemin = f"data/{ticker}.parquet"
    donnees_ticker = pd.read_parquet(chemin)
    donnees_ticker["rendement 1j"] = float("nan")

    for i in range(len(donnees_ticker["Close"])-1):
        rendement = donnees_ticker["Close"].iloc[i+1] / donnees_ticker["Close"].iloc[i] -1
        donnees_ticker.loc[donnees_ticker.index[i+1],"rendement 1j"] = rendement

    return donnees_ticker

def rendement_5J(ticker):
    dl.mettre_a_jour_donnees(ticker)
    chemin = f"data/{ticker}.parquet"
    donnees_ticker = pd.read_parquet(chemin)
    donnees_ticker["rendement 5j"] = float("nan")

    for i in range(len(donnees_ticker["Close"])-5):
        rendement = donnees_ticker["Close"].iloc[i+5] / donnees_ticker["Close"].iloc[i] - 1
        donnees_ticker.loc[donnees_ticker.index[i+5],"rendement 5j"] = rendement

    return donnees_ticker

def rendement_30J(ticker):
    dl.mettre_a_jour_donnees(ticker)
    chemin = f"data/{ticker}.parquet"
    donnees_ticker = pd.read_parquet(chemin)
    donnees_ticker["rendement 30j"] = float("nan")

    for i in range(len(donnees_ticker["Close"])-30):
        rendement = donnees_ticker["Close"].iloc[i+30] / donnees_ticker["Close"].iloc[i] - 1
        donnees_ticker.loc[donnees_ticker.index[i+30],"rendement 30j"] = rendement

    return donnees_ticker

def ecart_type_glissant(ticker):
    dl.mettre_a_jour_donnees(ticker)
    chemin = f"data/{ticker}.parquet"
    rendement1J = rendement_1J(ticker)
    ecart_type = rendement1J["rendement 1j"].rolling(20).std()
    return ecart_type

def z_score_glissant(ticker):
    dl.mettre_a_jour_donnees(ticker)
    chemin = f"data/{ticker}.parquet"
    donnees_ticker = pd.read_parquet(chemin)["Close"]
    ecart_type = ecart_type_glissant(ticker)
    rendement = rendement_1J(ticker)["rendement 1j"]
    moy_glissante = rendement.rolling(20).mean()
    z_score = (rendement - moy_glissante)/ecart_type
    return z_score