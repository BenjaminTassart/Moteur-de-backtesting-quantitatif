import src.moteur_simulation as ms
import pandas as pd
import pytest as pt

def test_moteur_simulation():

    cours_simules = pd.DataFrame(
    {
        "Close" : [
            100 , 110 , 99 , 118.80
        ]
    },

    index = pd.bdate_range("2026-01-05", periods=4)
    
    )

    taux_frais = 0.01
    frais_fixes = 0
    capital_initial = 1000

    signaux_position_2j = [1, 1, 0, 0]
    signaux_position_1j = [1, 0, 0, 0]
    signaux_sans_position = [0, 0, 0, 0]
    signaux_entree_finale = [0, 0, 0, 1]

    capital_attendu_position_2j = [1000 , 1089 , 980.10 , 970.299]
    capital_attendu_position_1j = [1000 , 1089 , 1078.11 , 1078.11]
    capital_attendu_sans_position = [1000 , 1000 , 1000 , 1000]
    capital_attendu_entree_finale = [1000 , 1000 , 1000 , 1000]

    capital_simule_position_2j = ms.simuler_evolution_capital(cours_simules,taux_frais,frais_fixes,signaux_position_2j,capital_initial)
    capital_simule_position_1j = ms.simuler_evolution_capital(cours_simules,taux_frais,frais_fixes,signaux_position_1j,capital_initial)
    capital_simule_sans_position = ms.simuler_evolution_capital(cours_simules,taux_frais,frais_fixes,signaux_sans_position,capital_initial)
    capital_simule_entree_finale = ms.simuler_evolution_capital(cours_simules,taux_frais,frais_fixes,signaux_entree_finale,capital_initial)

    assert len(capital_simule_position_2j) == len(capital_simule_position_1j) == len(capital_simule_sans_position) == len(capital_simule_entree_finale) == 4    

    for indice_seance in range(len(capital_attendu_position_2j)):
        assert pt.approx(capital_simule_position_2j[indice_seance]) == capital_attendu_position_2j[indice_seance]
        assert pt.approx(capital_simule_position_1j[indice_seance]) == capital_attendu_position_1j[indice_seance]
        assert pt.approx(capital_simule_sans_position[indice_seance]) == capital_attendu_sans_position[indice_seance]
        assert pt.approx(capital_simule_entree_finale[indice_seance]) == capital_attendu_entree_finale[indice_seance]
