from . import data_loader as dl
import pandas as pd

def rendement_1J(data_ticker):

    data_rendement5J = pd.DataFrame(index=data_ticker.index)
    data_rendement5J["rendement 1j"] = float("nan")

    for i in range(len(data_ticker["Close"])-1):
        rendement = data_ticker["Close"].iloc[i+1] / data_ticker["Close"].iloc[i] -1
        data_rendement5J.loc[data_ticker.index[i+1],"rendement 1j"] = rendement

    return data_rendement5J

def rendement_5J(data_ticker):

    data_rendement5J = pd.DataFrame(index=data_ticker.index)
    data_rendement5J["rendement 5j"] = float("nan")

    for i in range(len(data_ticker["Close"])-5):
        rendement = data_ticker["Close"].iloc[i+5] / data_ticker["Close"].iloc[i] - 1
        data_rendement5J.loc[data_ticker.index[i+5],"rendement 5j"] = rendement

    return data_rendement5J

def rendement_30J(data_ticker):

    data_rendement30J = pd.DataFrame(index=data_ticker.index)
    data_rendement30J["rendement 30j"] = float("nan")

    for i in range(len(data_ticker["Close"])-30):
        rendement = data_ticker["Close"].iloc[i+30] / data_ticker["Close"].iloc[i] - 1
        data_rendement30J.loc[data_ticker.index[i+30],"rendement 30j"] = rendement

    return data_rendement30J

def ecart_type_glissant(data_ticker):
    rendement1J = rendement_1J(data_ticker)
    ecart_type = rendement1J["rendement 1j"].rolling(20).std()
    return ecart_type

def z_score_glissant(data_ticker):
    ecart_type = ecart_type_glissant(data_ticker)
    rendement = rendement_1J(data_ticker)["rendement 1j"]
    moy_glissante = rendement.rolling(20).mean()
    z_score = (rendement - moy_glissante)/ecart_type
    return z_score