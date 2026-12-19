from . import moteur_simulation as ms
from . import features as ft
from statistics import stdev
from math import sqrt

def ratio_sharpe(data,taux_sans_risque,frais_marche_pourcentage,frais_marche_somme,signaux,somme_argent):

    liste_somme = ms.simuler_evolution_capital(data,frais_marche_pourcentage,frais_marche_somme,signaux,somme_argent) 

    validation = True
    for element in liste_somme:
        if element != liste_somme[0]:
            validation = False

    if validation or len(liste_somme) < 3:
        return None

    liste_rendement = []
    for i in range(len(liste_somme)-1):
        liste_rendement.append((liste_somme[i+1]/liste_somme[i]) - 1)

    volatilite = stdev(liste_rendement)
    
    if volatilite == 0:
        return None
    
    rendement_moyen = sum(liste_rendement) / len(liste_rendement)

    ratio = (rendement_moyen - taux_sans_risque) / volatilite

    return ratio

def drawdown_max(data,frais_marche_pourcentage,frais_marche_somme,signaux,somme_argent):

    baisse_max = 0
    perf = ms.simuler_evolution_capital(data,frais_marche_pourcentage,frais_marche_somme,signaux,somme_argent)
    max_somme = somme_argent

    for element in perf:

        if element < max_somme and 1 - element/max_somme > baisse_max:
            baisse_max = 1 - element / max_somme    

        if element > max_somme:
            max_somme = element 

    return baisse_max

def turnover(signaux):

    if len(signaux) < 2:
        return 0
    
    cumul_turnover = signaux[0]
    turnover = 0

    for i in range(len(signaux)-1):
        cumul_turnover += turnover
        if signaux[i] != signaux[i+1]:
            turnover = sqrt((signaux[i] - signaux[i+1])**2)
        else :
            turnover = 0

    return cumul_turnover * 100