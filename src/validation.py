import pandas as pd
import datetime as dt


def validation(data,nb_jour_sp):
    annees = []
    for date in data.index:
        if date.year not in annees:
            annees.append(date.year)
    annees.sort()

    nb_annees_test = len(annees) - 3
    nb_annees_entrainement = len(annees) - nb_annees_test
    decoupage = []

    for i in range(nb_annees_test):
        j = 0
        couplet = []
        while(data.index[j+nb_jour_sp].year != annees[nb_annees_entrainement + i]):
            j += 1
        couplet.append(pd.DataFrame(data.index[:j]))
        if (len(annees) - 1 <= i + nb_annees_entrainement):
            couplet.append(pd.DataFrame(data.index[j+nb_jour_sp:len(data.index)]))
        else : 
            x = j
            while(len(data.index) > x+nb_jour_sp and data.index[x+nb_jour_sp].year != annees[nb_annees_entrainement + i + 1]):
                x += 1
            couplet.append(pd.DataFrame(data.index[j+nb_jour_sp:x+nb_jour_sp]))
        decoupage.append(couplet)
        
    return decoupage
