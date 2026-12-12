import pandas as pd

def rendement_futur(data,nb_jour_sp):
    data_copy = data.copy()
    data_copy["cible xj"] = float("Nan")
    for i in range(len(data_copy)-nb_jour_sp):
        cible_xj = (data_copy["Close"].iloc[i+nb_jour_sp] / data_copy["Close"].iloc[i]) - 1
        data_copy.loc[data.index[i],"cible xj"] = cible_xj
    return data_copy["cible xj"]