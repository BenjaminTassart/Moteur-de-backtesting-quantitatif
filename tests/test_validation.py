import src.validation as vd
import pandas as pd
import pytest as pt
import datetime as dt 

dates = pd.bdate_range(start="2020-01-01", end="2025-12-31")

cours_simules = pd.DataFrame(
    {
        "Close": [100 + indice_seance * 0.1 for indice_seance in range(len(dates))]
    },
    index=dates
)

cours_originaux = cours_simules.copy()

debuts_entrainement = pd.to_datetime(["2020-01-01", "2020-01-01", "2020-01-01"])
fins_entrainement = pd.to_datetime(["2022-12-23", "2023-12-22", "2024-12-24"])

debut_test = pd.to_datetime(["2023-01-02", "2024-01-01", "2025-01-01"])
fin_test = pd.to_datetime(["2023-12-29", "2024-12-31", "2025-12-31"])

tailles_entrainement = [778, 1038, 1300]
taille_test = [260, 262, 261]

def test_validation():

    horizon_seances = 5
    fenetres_validation = vd.creer_fenetres_validation(cours_simules,horizon_seances)

    assert(len(fenetres_validation) == 3)
    pd.testing.assert_frame_equal(cours_originaux,cours_simules)

    taille_entrainement_precedente = 0

    for fenetre in fenetres_validation:
        assert(len(fenetre) == 2)

        dates_entrainement = set(fenetre[0][0])
        dates_test = set(fenetre[1][0])
        dates_communes = dates_entrainement.intersection(dates_test)
        assert(len(dates_communes) == 0)

        assert(len(fenetre[0])>taille_entrainement_precedente)
        taille_entrainement_precedente = len(fenetre[0])

    for indice_fenetre in range(len(tailles_entrainement)):
        assert len(fenetres_validation[indice_fenetre][0]) == tailles_entrainement[indice_fenetre]
        assert len(fenetres_validation[indice_fenetre][1]) == taille_test[indice_fenetre]
        assert fenetres_validation[indice_fenetre][0][0].iloc[-1] == fins_entrainement[indice_fenetre]
        assert fenetres_validation[indice_fenetre][1][0].iloc[0] == debut_test[indice_fenetre]
        assert fenetres_validation[indice_fenetre][0][0].iloc[0] == debuts_entrainement[indice_fenetre]
        assert fenetres_validation[indice_fenetre][1][0].iloc[-1] == fin_test[indice_fenetre]



        
    