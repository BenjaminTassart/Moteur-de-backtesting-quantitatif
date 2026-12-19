import pandas as pd


def creer_fenetres_validation(cours,horizon_seances):
    annees = []
    for date_seance in cours.index:
        if date_seance.year not in annees:
            annees.append(date_seance.year)
    annees.sort()

    nb_annees_test = len(annees) - 3
    nb_annees_entrainement = len(annees) - nb_annees_test
    fenetres_validation = []

    for indice_annee_test in range(nb_annees_test):
        fin_entrainement = 0
        fenetre_entrainement_test = []
        while(cours.index[fin_entrainement+horizon_seances].year != annees[nb_annees_entrainement + indice_annee_test]):
            fin_entrainement += 1
        fenetre_entrainement_test.append(pd.DataFrame(cours.index[:fin_entrainement]))
        if (len(annees) - 1 <= indice_annee_test + nb_annees_entrainement):
            fenetre_entrainement_test.append(pd.DataFrame(cours.index[fin_entrainement+horizon_seances:len(cours.index)]))
        else : 
            fin_test_avant_decalage = fin_entrainement
            while(len(cours.index) > fin_test_avant_decalage+horizon_seances and cours.index[fin_test_avant_decalage+horizon_seances].year != annees[nb_annees_entrainement + indice_annee_test + 1]):
                fin_test_avant_decalage += 1
            fenetre_entrainement_test.append(pd.DataFrame(cours.index[fin_entrainement+horizon_seances:fin_test_avant_decalage+horizon_seances]))
        fenetres_validation.append(fenetre_entrainement_test)
        
    return fenetres_validation
