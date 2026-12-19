from . import features as ft

def simuler_evolution_capital(cours,taux_frais,frais_fixes,signaux,capital):
    
    rendements_journaliers = ft.calculer_rendements(cours,1)
    en_position = 0
    frais_en_attente = False
    capital_par_seance = []

    for indice_seance in range(len(signaux)):

        if signaux[indice_seance] == 1 and en_position == 0 :
            if frais_en_attente :
                capital = (capital - frais_fixes) * (1 - taux_frais)        
            en_position = 1
            frais_en_attente = True
            capital_par_seance.append(capital)

        elif signaux[indice_seance] == 1 and en_position == 1 :
            if frais_en_attente:
                frais_en_attente = False
                capital = (capital - frais_fixes) * (1 - taux_frais)
            capital = capital * (1 + rendements_journaliers["rendement"].iloc[indice_seance])
            capital_par_seance.append(capital)

        elif signaux[indice_seance] == 0 and en_position == 1 :
            capital = capital  * (1 + rendements_journaliers["rendement"].iloc[indice_seance])
            if frais_en_attente :
                capital = (capital - frais_fixes) * (1 - taux_frais)
            en_position = 0 
            frais_en_attente = True
            capital_par_seance.append(capital)

        elif signaux[indice_seance] == 0 and en_position == 0 :
            if frais_en_attente:
                frais_en_attente = False
                capital = (capital - frais_fixes) * (1 - taux_frais)
            capital_par_seance.append(capital)

    return capital_par_seance