import src.features as ft
import pandas as pd

def rendement_futur(data):
    data_copy = data.copy()
    data_copy["cible 5j"] = float("Nan")
    for i in range(len(data_copy)-5):
        cible_5j = (data_copy["Close"].iloc[i+5] / data_copy["Close"].iloc[i]) - 1
        data_copy.loc[data.index[i],"cible 5j"] = cible_5j
    return data_copy["cible 5j"]