import pandas as pd

def calculer_rendements(cours,periode_seances):

    rendements = pd.DataFrame(index=cours.index)
    rendements["rendement"] = float("nan")

    for indice_seance in range(len(cours["Close"])-periode_seances):
        rendement_periode = cours["Close"].iloc[indice_seance+periode_seances] / cours["Close"].iloc[indice_seance] - 1
        rendements.loc[cours.index[indice_seance+periode_seances],"rendement"] = rendement_periode

    return rendements

def calculer_ecart_type_glissant(cours):
    rendements_journaliers = calculer_rendements(cours,1)
    ecart_type = rendements_journaliers["rendement"].rolling(20).std()
    return ecart_type

def calculer_z_score_glissant(cours):
    ecart_type = calculer_ecart_type_glissant(cours)
    serie_rendements_journaliers = calculer_rendements(cours,1)["rendement"]
    moyenne_glissante = serie_rendements_journaliers.rolling(20).mean()
    z_score = (serie_rendements_journaliers - moyenne_glissante)/ecart_type
    return z_score