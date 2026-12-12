from . import features as ft

def calcul_perdormance(data,frais_marche_pourcentage,frais_marche_somme,signaux,somme_argent):
    
    rendement_1J = ft.rendement(data,1)
    entrer = 0
    changement = False
    fin_de_sceances = []

    for i in range(len(signaux)):

        if signaux[i] == 1 and entrer == 0 :
            if changement :
                somme_argent = (somme_argent - frais_marche_somme) * (1 - frais_marche_pourcentage)        
            entrer = 1
            changement = True
            fin_de_sceances.append(somme_argent)

        elif signaux[i] == 1 and entrer == 1 :
            if changement:
                changement = False
                somme_argent = (somme_argent - frais_marche_somme) * (1 - frais_marche_pourcentage)
            somme_argent = somme_argent * (1 + rendement_1J["rendement"].iloc[i])
            fin_de_sceances.append(somme_argent)

        elif signaux[i] == 0 and entrer == 1 :
            somme_argent = somme_argent  * (1 + rendement_1J["rendement"].iloc[i])
            if changement :
                somme_argent = (somme_argent - frais_marche_somme) * (1 - frais_marche_pourcentage)
            entrer = 0 
            changement = True
            fin_de_sceances.append(somme_argent)

        elif signaux[i] == 0 and entrer == 0 :
            if changement:
                changement = False
                somme_argent = (somme_argent - frais_marche_somme) * (1 - frais_marche_pourcentage)
            fin_de_sceances.append(somme_argent)

    return fin_de_sceances