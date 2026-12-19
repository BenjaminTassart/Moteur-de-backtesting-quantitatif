import pandas as pd

def calculer_rendements_futurs(cours,horizon_seances):
    cours_avec_cible = cours.copy()
    cours_avec_cible["cible xj"] = float("Nan")
    for indice_seance in range(len(cours_avec_cible)-horizon_seances):
        rendement_a_horizon = (cours_avec_cible["Close"].iloc[indice_seance+horizon_seances] / cours_avec_cible["Close"].iloc[indice_seance]) - 1
        cours_avec_cible.loc[cours.index[indice_seance],"cible xj"] = rendement_a_horizon
    return cours_avec_cible["cible xj"]