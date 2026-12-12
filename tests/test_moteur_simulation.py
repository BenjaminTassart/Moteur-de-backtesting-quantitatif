import src.moteur_simulation as ms
import pandas as pd
import pytest as pt

def test_moteur_simulation():

    fausse_data = pd.DataFrame(
    {
        "Close" : [
            100 , 110 , 99 , 118.80
        ]
    },

    index = pd.bdate_range("2026-01-05", periods=4)
    
    )

    frais_marche_pourcentage = 0.01
    frais_marche_somme = 0
    somme_argent = 1000

    signal1 = [1, 1, 0, 0]
    signal2 = [1, 0, 0, 0]
    signal3 = [0, 0, 0, 0]
    signal4 = [0, 0, 0, 1]

    resultat1 = [1000 , 1089 , 980.10 , 970.299]
    resultat2 = [1000 , 1089 , 1078.11 , 1078.11]
    resultat3 = [1000 , 1000 , 1000 , 1000]
    resultat4 = [1000 , 1000 , 1000 , 1000]

    performance1 = ms.calcul_perdormance(fausse_data,frais_marche_pourcentage,frais_marche_somme,signal1,somme_argent)
    performance2 = ms.calcul_perdormance(fausse_data,frais_marche_pourcentage,frais_marche_somme,signal2,somme_argent)
    performance3 = ms.calcul_perdormance(fausse_data,frais_marche_pourcentage,frais_marche_somme,signal3,somme_argent)
    performance4 = ms.calcul_perdormance(fausse_data,frais_marche_pourcentage,frais_marche_somme,signal4,somme_argent)

    assert len(performance1) == len(performance2) == len(performance3) == len(performance4) == 4    

    for i in range(len(resultat1)):
        assert pt.approx(performance1[i]) == resultat1[i]
        assert pt.approx(performance2[i]) == resultat2[i]
        assert pt.approx(performance3[i]) == resultat3[i]
        assert pt.approx(performance4[i]) == resultat4[i]
