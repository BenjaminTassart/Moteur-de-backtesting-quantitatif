import pandas as pd

def rendement(data_ticker,nb_jour):

    data_rendement = pd.DataFrame(index=data_ticker.index)
    data_rendement["rendement"] = float("nan")

    for i in range(len(data_ticker["Close"])-nb_jour):
        rendement = data_ticker["Close"].iloc[i+nb_jour] / data_ticker["Close"].iloc[i] - 1
        data_rendement.loc[data_ticker.index[i+nb_jour],"rendement"] = rendement

    return data_rendement

def ecart_type_glissant(data_ticker):
    rendement1J = rendement(data_ticker,1)
    ecart_type = rendement1J["rendement"].rolling(20).std()
    return ecart_type

def z_score_glissant(data_ticker):
    ecart_type = ecart_type_glissant(data_ticker)
    rendement_1J = rendement(data_ticker,1)["rendement"]
    moy_glissante = rendement_1J.rolling(20).mean()
    z_score = (rendement_1J - moy_glissante)/ecart_type
    return z_score