import src.validation as vd
import pandas as pd
import pytest as pt
import datetime as dt 

dates = pd.bdate_range(start="2020-01-01", end="2025-12-31")

fausse_data = pd.DataFrame(
    {
        "Close": [100 + i * 0.1 for i in range(len(dates))]
    },
    index=dates
)

fausse_data_backup = fausse_data.copy()

debut_train = pd.to_datetime(["2020-01-01", "2020-01-01", "2020-01-01"])
fin_train = pd.to_datetime(["2022-12-23", "2023-12-22", "2024-12-24"])

debut_test = pd.to_datetime(["2023-01-02", "2024-01-01", "2025-01-01"])
fin_test = pd.to_datetime(["2023-12-29", "2024-12-31", "2025-12-31"])

taille_train = [778, 1038, 1300]
taille_test = [260, 262, 261]

def test_validation():

    nb_jour_sp = 5
    decoupage = vd.validation(fausse_data,nb_jour_sp)

    assert(len(decoupage) == 3)
    pd.testing.assert_frame_equal(fausse_data_backup,fausse_data)

    nb_jour_entrainement = 0

    for decoupe in decoupage:
        assert(len(decoupe) == 2)

        set1 = set(decoupe[0][0])
        set2 = set(decoupe[1][0])
        annees_communes = set1.intersection(set2)
        assert(len(annees_communes) == 0)

        assert(len(decoupe[0])>nb_jour_entrainement)
        nb_jour_entrainement = len(decoupe[0])

    for i in range(len(taille_train)):
        assert len(decoupage[i][0]) == taille_train[i]
        assert len(decoupage[i][1]) == taille_test[i]
        assert decoupage[i][0][0].iloc[-1] == fin_train[i]
        assert decoupage[i][1][0].iloc[0] == debut_test[i]
        assert decoupage[i][0][0].iloc[0] == debut_train[i]
        assert decoupage[i][1][0].iloc[-1] == fin_test[i]



        
    